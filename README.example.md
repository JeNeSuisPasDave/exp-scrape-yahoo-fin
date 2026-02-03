# About this project

Give a brief description of your project and why it exists.

## Note

This project was seeded from the ./skel-python starter kit. You can refresh 
the files delivered by this starter kit with the command:

```
rsync -au --exclude='/README*.md' skel-python/ newproject
```

Drop the 'u' option if you want to overwrite existing files, not just pick
up new files. If you done things well, overwriting should not hurt.

# TOC

* [Development](#development)

## Development

I have installed git and Python 3.11 using MacPorts. The scripts that setup
the virtual environment assume that installation.

To setup the development environment on OS X, clone the repo from GitHub, and
then `cd` in Terminal to the root of the cloned repository and do:

1. `./scripts/python-create-venv.sh`
1. `. ./venv311/bin/activate`
1. `./scripts/python-upgrade-pip.sh`
1. `./scripts/python-install-dependendencies-pip.sh`
1. `./scripts/python-upgrade-dependendencies-pip.sh`
1. `./scripts/git-init-repo.sh`
1. `./scripts/git-set-commitmessage.sh`
