# notify-kchat

GitHub action that sends a card about a commit, such as the outcome of its deploy, to [kChat](https://www.infomaniak.com/en/ksuite/kchat).

```yaml
notify:
  needs: deploy
  if: ${{ always() }}
  runs-on: ubuntu-latest
  steps:
    - uses: psyao/notify-kchat@<full commit SHA> # v1.0.1
      with:
        title: ${{ needs.deploy.result == 'success' && '✅ Deploy successful' || '❌ Deploy failed' }}
        color: ${{ needs.deploy.result == 'success' && '#36a64f' || '#e01e5a' }}
        sha: ${{ github.sha }}
        context: production
        webhook_url: ${{ secrets.KCHAT_WEBHOOK_URL }}
```

| Input | Required | |
| --- | --- | --- |
| `title` | yes | Title of the card |
| `color` | yes | Color of the card, in hex |
| `sha` | yes | Full SHA of the commit. On `workflow_run`, it is `github.event.workflow_run.head_sha`, not `github.sha` |
| `webhook_url` | yes | kChat's incoming webhook, from a secret |
| `context` | no | What the commit went to, such as `production` |
| `text` | no | Sentence above the links |

The card names the repository and links to it, to the run and to the commit.

A card kChat refuses, or a kChat still down after three more tries, fails the step. Add `continue-on-error: true` to let the run pass.

kChat's answer goes to the log only when it refuses the card: it names the channel and the user.

## Releasing

Tag the commit `vX.Y.Z` and publish a GitHub release from it. Dependabot then proposes it to the repositories that pin the action.
