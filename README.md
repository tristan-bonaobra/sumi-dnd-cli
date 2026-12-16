![Banner (Before and after)](assets/banner.png)

# sumi-dnd-cli

`sumi-dnd-cli` is the frontend for the Realms Unknown skill database. It is part of the Sumi-DND project, a Canva-to-query, end-to-end pipeline for Realms Unknown.

The pipeline is powered by controlled AI vision and structured LLM outputs and aims to answer the following player questions:

1. Where does this keyword appear?
2. Of all the skills in the campaign, is there one with a combination of these effects?
3. Of all the skills with this effect, which one might suit my playstyle best?

This part of the pipeline saves users from typing long and tricky SQL queries by abstracting the process into prefixed search.

## Links

| Subject | List |
| :--- | :---|
| Sumi-DND | [sumi-dnd-ingest](https://github.com/tristan-bonaobra/sumi-dnd-ingest) • [sumi-dnd-cli](https://github.com/tristan-bonaobra/sumi-dnd-cli) • [Realms Unknown](https://canva.link/8db9uozl15hiybu) |
| Main Tools | [sqlalchemy](https://github.com/sqlalchemy/sqlalchemy) • [pandas](https://github.com/pandas-dev/pandas)

## Usage guide

1. Download and run the latest release on GitHub.
2. Type nothing into the URL prompt and hit Enter. If using a custom Postgres database, prepare a link for a read-only role and enter that instead.
3. Enter search terms with prefixes followed by colons. Use underscores in place of spaces.

### List of search prefixes

| Prefix | Example values |
| :- | :- |
| `effect:` | damage, dot, cc, buff, debuff, cleanse, sustain, antiheal, stealth, perception, resources, summon, persuasion, any, null |
| `skill:` | pulsefire, hyper_flux, ... |
| `target:` | single, multi, self, random, revenge, auto, sacrifice, field, null |
| `type:` | ability, passive |
| `class:` | berserker, cleric, ... |
| `keyword:` | stun, rage, ... |

## Architecture and design decisions

The underlying SQL schema in the backend creates a heavily layered, high-level "search" view—the columns of which this program navigates. For example, searching by `effect:` selects the Effects column by pattern-matching, as the data at this point is concatenated by comma for human readability.

Yes, that is a hardcoded Postgres link you see in the code. Rest assured, it is a thoroughly locked down read-only role with strict connection and session limits, and data is meant to be scraped, anyway.

## Credits

Tristan Bonaobra (Author)

Zedryck Pugayan (Creative Director)