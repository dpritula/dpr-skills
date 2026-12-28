# Adapter: a server with containers

One or a few own or rented servers with Docker Compose, images built by CI and kept in a registry. Written before the first real release by it: what a release proves wrong is corrected here through the journal.

| Question | Answer by default |
|---|---|
| Artifact | an image in the registry, built by CI on the tag. Labelled with the version and the commit, used by its digest (`image@sha256:...`): a tag can move, a digest cannot |
| Delivery | the server pulls the image; nothing has to reach the server from outside. In production the compose file names the digest or the exact version, never `latest`. Minutes |
| Settings and secrets | an env file or secret files on the server, outside the repository; `.env.example` in the repository names them all. Compare names only: `cut -d= -f1` of both |
| Migrations | one step of its own before the new version starts, by a one-off container of the new image. Not hidden in the start of the app: a failure must stop the release while the old version still runs |
| Which version, is it alive | the app prints its version at start and shows it in its health check; `docker compose ps` says `healthy`; `docker inspect --format '{{.Image}}'` |
| Way back | the compose file with the previous digest, `docker compose up -d`. Works as long as the old image is on the server and the schema still fits it |
| Outside review | none |
| Signals | an outside health check, the app's error alerts, container restarts, disk space, the age of the last backup |

## The steps

The project's commands go into its `docs/release.md`; this is their order.

1. **Look:** the running digest (it is the way back: write it down), disk space, the health of all services, `docker compose config` with the new file.
2. **Pull** the new image. Production does not notice. Check the digest.
3. **Back up** the database, verified. Only with a migration, or by the project's own rule.
4. **Migrate** with the new image while the old version runs: the Compatibility gate is what makes this safe.
5. **Switch:** the new digest, `docker compose up -d --wait <service>`. Only the services that change. Its healthcheck decides whether it succeeded; without one `--wait` proves only that it runs.
6. **Check** the version, the logs of the first minutes (bounded, no data of users), the main scenario.

## Where it goes wrong

- **One instance means a gap** while the container is replaced: seconds, but named as downtime. A process that polls or works through a queue must finish or give back what it holds: check that it stops on `SIGTERM` within the grace period, and that two of them never run at once if they must not.
- **`restart: always` hides a crash loop:** look at the number of restarts, not only at `Up`.
- **The architecture:** an image built for another processor than the server's starts nowhere. Native modules make it worse.
- **`docker image prune`** takes the way back with it. Keep the last two released images.
- **The compose file on the server is not the one in the repository.** Compare before step 5; a difference is a finding, not something to overwrite.
- **A database's own image** is not part of an app release: upgrading it is a `/dpr-chore`.
- **An automatic updater** on the server (it watches a tag and pulls) makes the push of the tag a deploy: then all gates close before the tag, or it is switched off by `/dpr-chore`.
