WORKSHOP_NAME = coding-environment
WORKSHOP_HOME = /home/workshop

CHARM_TEST_VM_NAME ?= charm-testing
CHARM_TEST_CONTROLLER ?= charm-testing
CHARM_TEST_MODEL ?= testing
CHARM_TEST_CPUS ?= 4
CHARM_TEST_MEMORY ?= 8G
CHARM_TEST_DISK ?= 40G
CHARM_TEST_IMAGE ?= 24.04
CHARM_TEST_LXD_CHANNEL ?= 5.21/stable
CHARM_TEST_JUJU_CHANNEL ?= 3/stable

CHARM_TEST_ARGS = \
	--vm-name '$(CHARM_TEST_VM_NAME)' \
	--controller '$(CHARM_TEST_CONTROLLER)' \
	--model '$(CHARM_TEST_MODEL)' \
	--cpus '$(CHARM_TEST_CPUS)' \
	--memory '$(CHARM_TEST_MEMORY)' \
	--disk '$(CHARM_TEST_DISK)' \
	--image '$(CHARM_TEST_IMAGE)' \
	--lxd-channel '$(CHARM_TEST_LXD_CHANNEL)' \
	--juju-channel '$(CHARM_TEST_JUJU_CHANNEL)'

.PHONY: charm-test-setup
charm-test-setup:
	uv run scripts/charm_test_environment.py setup $(CHARM_TEST_ARGS)

.PHONY: charm-test-teardown
charm-test-teardown:
	uv run scripts/charm_test_environment.py teardown $(CHARM_TEST_ARGS)

.PHONY: yubikey
yubikey:
	workshop connect $(WORKSHOP_NAME)/yubikey-sdk:yubikey :custom-device
	workshop exec -- sudo chmod 606 /dev/hidraw* || true
	cat ~/.ssh/id_ed25519_sk.pub | workshop exec -- tee $(WORKSHOP_HOME)/.ssh/id_ed25519_sk.pub > /dev/null
	cat ~/.ssh/id_ed25519_sk | workshop exec -- tee $(WORKSHOP_HOME)/.ssh/id_ed25519_sk > /dev/null
	workshop exec -- sudo chmod 600 $(WORKSHOP_HOME)/.ssh/id_ed25519_sk

	