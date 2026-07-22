WORKSHOP = coding-environment
HOME = /home/workshop/

.PHONY: yubikey
yubikey:
	workshop connect $(WORKSHOP)/yubikey-sdk:yubikey :custom-device
	workshop exec -- sudo chmod 600 /dev/hidraw*
	cat ~/.ssh/id_ed25519_sk.pub | workshop exec -- tee $(HOME)/.ssh/id_ed25519_sk.pub > /dev/null
	cat ~/.ssh/id_ed25519_sk | workshop exec -- tee $(HOME)/.ssh/id_ed25519_sk > /dev/null