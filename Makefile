WORKSHOP_NAME = coding-environment
WORKSHOP_HOME = /home/workshop

.PHONY: yubikey
yubikey:
	workshop connect $(WORKSHOP_NAME)/yubikey-sdk:yubikey :custom-device
	workshop exec -- sudo chmod 606 /dev/hidraw* || true
	cat ~/.ssh/id_ed25519_sk.pub | workshop exec -- tee $(WORKSHOP_HOME)/.ssh/id_ed25519_sk.pub > /dev/null
	cat ~/.ssh/id_ed25519_sk | workshop exec -- tee $(WORKSHOP_HOME)/.ssh/id_ed25519_sk > /dev/null
	workshop exec -- sudo chmod 600 $(WORKSHOP_HOME)/.ssh/id_ed25519_sk
