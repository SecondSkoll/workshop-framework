# How to use Yubikey for SSH authentication from within a Workshop container

This will allow your agents to run wild and free \- as you will be prompted for any SSH actions. This guide skips over adding your public key to any services / devices you may want to gate access to. The usual suspects (GitHub, Launchpad) have pretty decent docs on the topic.

NOTE: **Seems to have issues working after a restart.**

ADDITIONAL NOTE: This was developed using a Yubikey 5 nano and may need modification for other models.

# Set up a PIN on your Yubikey

Setting up Yubikey authentication for passkeys requires your key to be configured with a PIN (and potentially a fingerprint, depending on the key). Download the [Yubikey Authenticator](https://www.yubico.com/products/yubico-authenticator/#h-download-yubico-authenticator), extract the software and run it with your Yubikey plugged in. Select your key and go to **Passkeys** to set a PIN for your key.

Note: It is critical to remember your PIN.

# Generating an SSH key on a Yubikey

To generate an SSH key stored on your Yubikey:

1. Insert your security key and open a terminal.  
2. Run the following command:

```
ssh-keygen -t ed25519-sk -O resident -O verify-required -C "<name>@canonical.com"
```

3. When prompted, enter your PIN and touch the security key.  
4. Save the generated files (`id_ed25519_sk` and `id_ed25519_sk.pub`) in your `~/.ssh` directory.

# Configure Workshop to access the key

Add a custom SDK to Workshop to add your Yubikey as a device. Using the [vendor ID of Yubico](https://devicehunt.com/view/type/usb/vendor/1050) we can easily mount the device to Workshop.

First create an SDK definition:

```
name: yubikey-sdk
plugs:
  yubikey:
    interface: custom-device
    subsystem: hidraw
    vendorid: "1050"
```

This defines a [custom device](https://ubuntu.com/workshop/docs/reference/definition-files/_interfaces/custom-device/#custom-device-interface) as a plug for your Workshop. Note that Workshop only provides a single plug for custom device plugs, and other custom device plugs will not be able to be connected at the same time as your Yubikey.

If the above SDK definition is located in `.workshop/yubikey-sdk/sdk.yaml`, then the following line should be added to your `workshop.yaml` file:

```
sdks: 
  - name: project-yubikey-sdk
```

Custom device plugs must be added manually. With the Workshop container operational (by launching or starting), connect the plug and set the correct permissions by running the following commands:

```
workshop connect <workshop-name>/yubikey-sdk:yubikey :custom-device
workshop exec -- sudo chmod 600 /dev/hidraw*
```

Then copy your keys to the Workshop container, and set the correct permissions for the private key:

```
cat ~/.ssh/id_ed25519_sk.pub | workshop exec -- tee /home/workshop/.ssh/id_ed25519_sk.pub > /dev/null
cat ~/.ssh/id_ed25519_sk | workshop exec -- tee /home/workshop/.ssh/id_ed25519_sk > /dev/null
workshop exec -- sudo chmod 600 /home/workshop/.ssh/id_ed25519_sk
```

Once done, you will be able to use your Yubikey for SSH permissioning.

# Additional information

## Key safety

When you set up a Yubikey to authenticate SSH, the key that is generated is actually stored on the Yubikey itself \- and not your host device. The key that is generated (`id_ed25519_sk`) in the above example, is just a pointer to the key on the Yubikey.

This means it’s perfectly fine to copy the keys over to the container \- as they can’t be used without the presence of the Yubikey and physical prompting of the Yubikey.

## Optimisations

The keys could probably be mounted rather than copied over \- but given the `hidraw` mounts need to have permissions changed it’s arguably less complex to use some commands rather than add another plug to the workshop definition.

I’m personally just using a Makefile after a significant refresh:

```
WORKSHOP_NAME = coding-environment
WORKSHOP_HOME = /home/workshop

.PHONY: yubikey
yubikey:
        workshop connect $(WORKSHOP_NAME)/yubikey-sdk:yubikey :custom-device
        workshop exec -- sudo chmod 600 /dev/hidraw* || true
        cat ~/.ssh/id_ed25519_sk.pub | workshop exec -- tee $(WORKSHOP_HOME)/.ssh/id_ed25519_sk.pub > /dev/null
        cat ~/.ssh/id_ed25519_sk | workshop exec -- tee $(WORKSHOP_HOME)/.ssh/id_ed25519_sk > /dev/null
        workshop exec -- sudo chmod 600 $(WORKSHOP_HOME)/.ssh/id_ed25519_sk
```

