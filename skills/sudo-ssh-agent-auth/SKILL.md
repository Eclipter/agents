---
name: sudo-ssh-agent-auth
description: "Enable sudo authentication via a forwarded SSH agent, including
  Cursor."
---

# Sudo SSH agent auth

Cursor sets `SSH_AUTH_SOCK` to a user-owned symlink in sticky `/tmp` and
retargets it on reconnect. With `fs.protected_symlinks=1`, root cannot follow
that link, so `pam_ssh_agent_auth` fails.

Install a root-owned executable wrapper at `/usr/local/bin/sudo`. It resolves
the link as the invoking user, then executes the real sudo with the resolved
path. Resolve it on every invocation so reconnects keep working; leave the
parent shell's `SSH_AUTH_SOCK` unchanged.

## Principles

Keep `fs.protected_symlinks` enabled and retain SSH-agent authentication rather
than adding `NOPASSWD`.

## Workflow

1. Install the `pam_ssh_agent_auth` module. Skip if it is already installed.

   Debian/Ubuntu:

   ```bash
   apt-get install -y libpam-ssh-agent-auth
   ```

   RHEL/Fedora:

   ```bash
   dnf install -y pam_ssh_agent_auth
   ```

2. Enable the module before the common auth include in `/etc/pam.d/sudo`, if it
   is not there yet. On RHEL-family systems the include line is `auth include
   system-auth`. The sed regex already handles both. `%h` makes the module trust
   the invoking user's own `~/.ssh/authorized_keys`; preserve an existing
   `file=` or authorized-keys command instead of replacing its key policy.
   Before the edit, copy the file to `/etc/pam.d/sudo.bak` if that backup does
   not exist yet. After the edit, verify the module was actually inserted before
   password authentication. If the auth stack differs from these patterns, adapt
   to the actual file. If the result looks wrong, restore from the backup.

   ```bash
   grep -q pam_ssh_agent_auth /etc/pam.d/sudo || {
       [ -f /etc/pam.d/sudo.bak ] || cp /etc/pam.d/sudo /etc/pam.d/sudo.bak
       sed -i \
           -E '0,/^(@include[[:space:]]+common-auth|auth[[:space:]]+include[[:space:]]+system-auth)/s||auth       sufficient   pam_ssh_agent_auth.so file=%h/.ssh/authorized_keys\n&|' \
           /etc/pam.d/sudo
   }
   grep pam_ssh_agent_auth /etc/pam.d/sudo
   ```

   `sudo -i` uses `/etc/pam.d/sudo-i`. If that file has its own `auth` stack
   instead of including `sudo`, back it up to `/etc/pam.d/sudo-i.bak` if that
   backup does not exist yet, then insert the same `pam_ssh_agent_auth` line
   before its first `auth` line, keeping any existing `file=` policy.

   ```bash
   grep -Eq '^(@include|auth[[:space:]]+include)[[:space:]]+sudo$' /etc/pam.d/sudo-i 2>/dev/null ||
       grep -q pam_ssh_agent_auth /etc/pam.d/sudo-i 2>/dev/null ||
       [ ! -f /etc/pam.d/sudo-i ] || {
           [ -f /etc/pam.d/sudo-i.bak ] || cp /etc/pam.d/sudo-i /etc/pam.d/sudo-i.bak
           sed -i \
               -E '0,/^auth/s||auth       sufficient   pam_ssh_agent_auth.so file=%h/.ssh/authorized_keys\n&|' \
               /etc/pam.d/sudo-i
       }
   cat /etc/pam.d/sudo-i
   ```

3. Configure the global defaults below in `/etc/sudoers.d/ssh-auth-sock` with
   mode `0440`. Sudo 1.9.10 added `noninteractive_auth` for PAM authentication
   with `sudo -n`. If the host's sudo does not support this option, omit it.
   Skip the edit if all supported settings already apply globally. Inspect an
   existing file before editing and preserve unrelated rules. Validate the
   snippet and full configuration with `visudo -cf` and restore the previous
   content if validation fails. This configures authentication. The user still
   needs sudo permission.
   Always use global `Defaults`. Replace user-specific `SSH_AUTH_SOCK` rules with the global rule.

   ```bash
   cat > /etc/sudoers.d/ssh-auth-sock << 'EOF'
   Defaults env_keep += "SSH_AUTH_SOCK", noninteractive_auth
   EOF
   chown root:root /etc/sudoers.d/ssh-auth-sock
   chmod 0440 /etc/sudoers.d/ssh-auth-sock
   visudo -cf /etc/sudoers.d/ssh-auth-sock
   visudo -cf /etc/sudoers
   ```

4. Verify that `/usr/bin/sudo` is the real sudo executable and
   `/usr/bin/readlink` supports `-f`. Adapt the absolute paths below if the host
   differs; never locate sudo through `PATH` from inside its wrapper. Inspect
   `/usr/local/bin/sudo` first: skip an identical wrapper and preserve or adapt
   any unrelated existing implementation. Create the wrapper as root, owned by
   `root:root` with mode `0755`, without a setuid bit.

   ```bash
   cat > /usr/local/bin/sudo << 'EOF'
   #!/bin/sh
   if [ -L "${SSH_AUTH_SOCK:-}" ]; then
       SSH_AUTH_SOCK=$(/usr/bin/readlink -f -- "$SSH_AUTH_SOCK") || exit 1
       export SSH_AUTH_SOCK
   fi
   exec /usr/bin/sudo "$@"
   EOF
   chown root:root /usr/local/bin/sudo
   chmod 0755 /usr/local/bin/sudo
   ```

5. Verify `/usr/local/bin` precedes `/usr/bin` in the intended user's and Cursor
   agent's actual `PATH`. If it does not, fix the environment that launches that
   session. Explicit `/usr/bin/sudo` calls bypass the wrapper; report this
   limit. Do not replace the distribution's sudo binary.

### Verify

Verify as the intended non-root user, both in a fresh terminal and through the
Cursor agent when it is part of the task. A root session or a cached sudo
timestamp does not prove authentication works.

- `command -v sudo` resolves to `/usr/local/bin/sudo`.
- `sudo -k id` authenticates through the SSH agent and returns `uid=0(root)`
  without a password. Corroborate with the PAM authentication log.
- With `noninteractive_auth` enabled, `sudo -k -n id` also authenticates through
  the SSH agent without a password.
- `sudo -k -i id` also authenticates through the SSH agent without a password.
- The parent shell's `SSH_AUTH_SOCK` remains the Cursor symlink, while `sudo
  printenv SSH_AUTH_SOCK` shows its resolved target.
- If agent execution cannot be invoked from the current tools, request a
  targeted check from that agent and distinguish it from tests performed through
  SSH.
