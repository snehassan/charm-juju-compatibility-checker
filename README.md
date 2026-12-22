# will-it-deploy

Check whether a Juju charm supports your Juju version **before** you deploy it.

**Try it in your browser:** https://charm-juju-compatibility-checker.vercel.app

## Why I built this

I tried to deploy a charm and only found out afterwards that it didn't support my version of Juju. The information was on Charmhub all along, inside each revision's `assumes` rules, but I couldn't find a quick way to check it up front. So I built one.

## Install

You need Python 3.

```bash
git clone https://github.com/snehassan/charm-juju-compatibility-checker.git
cd charm-juju-compatibility-checker
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Use

### In the terminal

Give it a charm name and your Juju version:

```bash
python main.py postgresql-k8s --juju 3.6.0
```

```
YES 957 16/stable, 16/candidate, 16/beta
YES 958 16/stable, 16/candidate, 16/beta
YES 989 16/edge
YES 991 16/edge
UNKNOWN 20 latest/stable
YES 960 14/stable, 14/candidate, 14/beta
YES 959 14/stable, 14/candidate, 14/beta
YES 988 14/edge
YES 987 14/edge

Stable channels that work: 16/stable, 14/stable
```

The same charm on Juju 4.0.0 gets no `YES` at all, and the output ends with:

```
No stable channel is confirmed to work with Juju 4.0.0
```

Each line shows the answer, the revision number, and the channels that point to that revision. Results come from Charmhub at the time you run it, so yours may differ.

### In the browser

Use the [live version](https://charm-juju-compatibility-checker.vercel.app), or run the web page yourself:

```bash
python app.py
```

Then open http://localhost:8000.

## What the answers mean

| Answer | Meaning |
|---|---|
| `YES` | Your Juju version meets all of the charm's rules |
| `NO` | Your Juju version breaks at least one rule |
| `UNKNOWN` | The charm lists no rules, so Juju will just try to deploy it |

## How it works

1. Ask Charmhub for the charm's channels and the revision each one points to.
2. Ask Charmhub for the `assumes` rules of each revision.
3. Compare those rules, including nested `any-of` and `all-of` groups, with your Juju version.

| File | Job |
|---|---|
| `rules.py` | Compares versions and checks rules |
| `charmhub.py` | Gets data from Charmhub |
| `checker.py` | Joins the two and gives an answer for each revision |
| `main.py` | The terminal version |
| `app.py` | The web version, built with Flask |
| `templates/index.html` | The web page |
| `test_rules.py` | Tests for `rules.py` |

## Limits

- `YES` means Juju won't refuse the charm because of its rules. It doesn't promise the charm will run well.
- It doesn't check your cloud type. If a charm needs Kubernetes, it assumes you have it.
- It doesn't show which CPU type each revision is for, so a channel can appear on more than one line.
- It accepts plain versions such as `3.6.0`, not `3.6-beta1`.

## Run the tests

```bash
python -m pytest
```
