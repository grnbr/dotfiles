FROM archlinux

RUN pacman -Syu --noconfirm sudo python \
    && useradd -m tester \
    && echo "tester:test" | chpasswd \
    && echo "tester ALL=(ALL) NOPASSWD: ALL" > /etc/sudoers.d/tester

USER tester
WORKDIR /dotfiles
