# Last Game

## Credits & Info

This project was created for USU CS-3450 Spring 2025 semester by the following individuals:

* Isaac Henrie
* Logan Mattson
* Brad McBride
* Toby Reid
* Roxanne Seeley
* Tanner Singleton
* Haley Smith

## Building the Project

*TODO*

## Running the Application

*TODO*

## GitLab Requirements & Tips

### Working in Branches

Ensure all development is performed on a separate branch (*not* `master`).
You can do so with `git checkout`:

```bash
git checkout -b new-branch-name
```

The `-b` tag will create a new branch if one does not exist.

Push your branch changes to GitLab:

```bash
git push -u origin new-branch-name
```

The `-u` tag will set that branch, in the remote repo, as the "upstream" branch,
meaning Git will push to that remote branch every time you run a `git push` without
other arguments.

Often, you'll need to merge branches&mdash;for example, if another person's branch contains a
bug fix.
To start, attempt to merge the source branch into your working branch:

```bash
git checkout my-working-branch
git merge source-branch
```

If Git reports merge conflicts, I recommend using the
[GitLens](https://marketplace.visualstudio.com/items?itemName=eamodio.gitlens) extension for
resolutions, as it is a precise visual indicator.
When finished, run `git commit` to finish the merge.

### Issues & Kanban Board

Issues help a team track items of importance, as well as who is working on what.
You can access GitLab Issues by clicking `Plan` in the left bar, then `Issues` in the dropdown.

For better clarity, we'll mainly focus on the `Issue board` (also under `Plan`), a Kanban board
for managing Issues.

#### Creating a New Issue

Create a new issue by clicking the `+` (plus) icon in one of the columns.

* Give the Issue a relevant (but succinct) Title
* Click the new Issue to open details on the right side of your window
* Ensure the Issue has **at least** the following information:
  * Milestone (Sprint)
    * If this issue is not planned for the near future (or at all), issue it the `Unplanned`
      Milestone
  * Labels
    * It should already have the label from the column you created the issue in
    * Add a categorical label (such as `Documentation` or `Testing`) for clarity
  * Description
    * You'll need to navigate to the `Issues` page, then hit `Edit`, to add this

#### Taking or Assigning an Issue

If you need something to do and have not been specifically assigned, the Issue Board is a great
place to start!
Locate an Issue in the backlog (`To-Do`) that seems interesting to you.

* Click the Issue. A panel should appear on the right side of the window
  * Under **Assignee**, click `assign yourself`
    * If assigning someone else, hit `Edit` instead
* Click and drag the Issue to the `In Progress` column to indicate it is in the works

GitLab lacks functionality to assign an Issue to multiple people.
If multiple people are working on a single Issue, consider breaking it into multiple pieces,
or simply assign the Issue leader with the ticket.

#### Closing an Issue

As far as I can tell, GitLab lacks the capability to automagically close an issue with a Merge
Request. Thus, when merging in a MR or otherwise finishing with your ticket, locate the Issue
details under `Issues` and hit `Close issue`, or drag the Issue into the `Closed` section of the
`Issue board`.

### Merge Requests

Though most Merge Requests will take the form of development branch &rarr; `master`, Merge Requests
are generally good ways to ensure no bugs are introduced prior.

#### Creating a Merge Request

When you push a branch or branch changes to GitLab, part of the response will say something like
this:

```null
remote: To create a merge request for gitlab-notes, visit:
remote:   https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/merge_requests/new?merge_request%5Bsource_branch%5D=gitlab-notes
```

Navigate to the given web page to create a merge request.

Alternatively, on our [GitLab repo](https://gitlab.cs.usu.edu/cs3450-team0/last-game/), in the
left bar, click `Code` then `Merge requests` in the dropdown.
Click `New merge request`, then select your working branch as the **Source branch**.

In either case, you'll want to take care that you set the **Target branch** correctly.
Normally, this will be `master`, but you may wish to merge into someone else's branch in certain
circumstances.

Finally, ensure that, if the MR is related to an Issue, you tag said issue using `#00`, replacing
`00` with the Issue number. GitLab will automatically make a link out of that.

#### Reviewing a Merge Request

If you have the time, or the request is into `master`, you should review all Merge Requests.
Here are some pointers to keep in mind:

* Completion
  * Is the Request ready to be merged, or is it still in progress?
  * If the Request is still in progress, it should be marked as a `Draft`, with no reviews performed
    thereon
* Testing
  * Run a `git checkout` on your local machine for the Source branch; does everything still
    work as expected?
  * Remember to do a `git pull origin <branch-name>`, in case your local machine is not up-to-date!
* Code Quality
  * All code should be run past a linter by the developer (e.g., Python's **pylint**)
  * Generally, line widths should not exceed 100 characters (if needed though, most linters feature
    the ability to temporarily disable this check)
  * Perform a subjective analysis
    * Does the code make sense as you follow it?
    * Could the code be split into smaller functions?
    * Does this code have a clear purpose (i.e., no unused functions)?
  * All code should be well tested, or have an Issue submitted to make relevant tests
* Merge Conflicts
  * If GitLab is reporting any merge conflicts, these should be resolved by the developer prior
    to submitting a Request
  * Sometimes, changes are made to the Target branch that result in merge conflicts; these should
    be resolved by the developer at earliest convenience
* Target branch
  * Does the Source branch belong as being merged into the Target branch? or should it be merged
    elsewhere?

You don't need to nitpick (we aren't going for perfection), but if you notice a mistake, there is
no harm in pointing it out; worst-case scenario, the developer provides justification and you both
move on with your days.

#### Merging a Merge Request

* Only merge a Merge Request if you are the developer of said Request
* Merge a Merge Request *if* and *only if* **all** relevant parties have provided approving reviews
  * For example, if you, Jonathan, and Joseph are working together on branch `unit-tests`, and you
    make a MR from `unit-tests-file01` into `unit-tests`, you should receive approving reviews from
    both Jonathan and Joseph.
    Others may also contribute reviews, but this is not required.
  * Another example: if you and Josuke are working together on branch `audio-functionality`, and you
    make a MR from `audio-functionality` into `master`, you should receive approving reviews from
    *everyone* in the group, since this MR directly affects everyone.
* Generally, ensure that all branch commits are being **squashed** when merging
  * This helps reduce bloat in the `git log` on the `master` branch
