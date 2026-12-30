# PR Watch

Watch a GitHub pull request from the home screen. The tile shows the pull request state, CI
status, the latest review remarks and two buttons: refresh and open the PR in GitHub. Tap the
tile to open the full screen with all review comments and fields to choose any public
repository (`owner/repo`) and PR number.

It uses GitHub's public REST API without a token. Unauthenticated requests are limited by
GitHub (60 requests per hour per IP); the widget refreshes every 10 minutes and also has a
manual refresh button. The interface text is localized in `strings`: English is the default set, with Russian included.
