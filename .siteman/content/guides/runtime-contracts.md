---
title: "Runtime contracts"
description: "Keep a Minix home usable when a Basix system feature is absent."
weight: 40
---

Minix emits Home Manager configuration. Basix emits NixOS configuration. Either layer can build without the other.

A home can use a Basix system feature only when it skips or falls back cleanly without that feature.

## System services and login state

Basix can enable linger for an account. With linger, user services and timers run without a login. Without linger, they run only while the account is logged in.

Minix warns when linger is off. The warning names `loginctl enable-linger USER`. Minix still applies the home.

`after` and `wants` order user units only. The user manager does not see system units. Use a condition or a bounded `pre_start` step when a user service needs a system feature.

## Desktop defaults and ports

Basix can put default Hyprland and Noctalia files under `/etc/xdg`. A file in the home takes priority. Without the system Hyprland file, Minix loads its base look. Noctalia writes only the settings that you set.

A home service can listen on a port. Only the system layer opens the firewall. Write the port in `system.py` on a Basix host. Minix opens no ports.
