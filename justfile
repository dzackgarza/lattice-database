ai_review_ci_schema_version := "1"
ai_review_ci_profile := "sage"
ai_review_ci_ref := "main"
ai_review_ci_release_channel := "main"
ai_review_ci_workflow_template_version := "1"
ai_review_ci_local_delegation := "global-justfile"
ai_review_ci_default_branch := "main"

[doc("List available recipes")]
[private]
default:
    @just --list

[doc("Check a full clone against main and the tree recorded before the history rewrite.")]
[private]
check-history-copy copy=".":
    git -C {{quote(copy)}} fsck --full
    @test "$(git -C {{quote(copy)}} rev-parse --is-shallow-repository)" = false
    @test "$(git -C {{quote(copy)}} rev-parse 'main^{tree}')" = "$(git rev-parse 'main^{tree}')"
    @test "$(git -C {{quote(copy)}} rev-parse 'e9c62e9393069a4b088a3b8e259383af31a070ff^{tree}')" = 8c0b775e437799a14909c6b3de23465ef908620f
    @found=$(git -C {{quote(copy)}} rev-list --all --max-count=1 -- lattices certificates certificates.yaml failures failures.yaml exceeded.yaml retired-tags.yaml gram-index.json) && test -z "$found"

[doc("Run lattice-database workflows in the repository's Sage Python with both source trees visible.")]
[private]
[positional-arguments]
_latticedb *ARGS:
    scripts/database/command "$@"

[doc("Author a lattice card from its Gram tensor: `just new --gram '[[2,1],[1,2]]' --name A2 --latex A_2`")]
[private]
[positional-arguments]
new *ARGS:
    just _latticedb new "$@"

[doc("Author all canonical sums of known untwisted indecomposables up to rank 10 and form content 2")]
[private]
[positional-arguments]
populate-standard-sums *ARGS:
    just _latticedb populate-standard-sums "$@"

[doc("Store a caller-chosen prefix of the preamble's unbounded construction enumeration")]
[private]
[positional-arguments]
populate-construction-prefix *ARGS:
    just _latticedb populate-construction-prefix "$@"

[doc("Author tensor products of known specimens and their proper integral overlattices")]
[private]
[positional-arguments]
populate-standard-products *ARGS:
    just _latticedb populate-standard-products "$@"

[doc("Author proper integral overlattices of selected existing lattice cards")]
[private]
[positional-arguments]
populate-overlattices *ARGS:
    just _latticedb populate-overlattices "$@"

[doc("Author a morphism on source card S: `just morphism 0016 0016 --name exchange --matrix '[[0,1],[1,0]]'`")]
[private]
[positional-arguments]
morphism SOURCE TARGET *ARGS:
    just _latticedb morphism "$@"

[doc("Convert stored source rows into permanent lattice cards")]
[private]
[positional-arguments]
seed *ARGS:
    just _latticedb seed "$@"

[doc("Seed the regular and spinor regular ternary forms, their values certified by citation")]
[private]
[positional-arguments]
regular-ternaries *ARGS:
    just _latticedb regular-ternaries "$@"

[doc("Compute and store derived fields on existing cards")]
[private]
[positional-arguments]
enrich *ARGS:
    just _latticedb enrich "$@"

[doc("CI certification: compute uncertified values, replace disagreements, and write certificate hashes")]
[private]
[positional-arguments]
certify *ARGS:
    just _latticedb certify "$@"

[doc("Inspect recorded certification failures and their triage history")]
[positional-arguments]
[private]
certification-failures *ARGS:
    just _latticedb certification-failures "$@"

[doc("Release a failed computation: TAG block.field --note 'repair or investigation'")]
[positional-arguments]
[private]
retry-computation *ARGS:
    just _latticedb retry-computation "$@"

[doc("Report stored-card inconsistencies, delegating mathematical checks to the preamble")]
[private]
[positional-arguments]
verify *ARGS:
    just _latticedb verify "$@"

[doc("Export the readable record at a permanent address")]
[private]
card tag:
    just _latticedb card {{tag}}

[doc("Find the permanent record of a JSON Gram tensor")]
[private]
tensor gram:
    just _latticedb tensor {{quote(gram)}}

[doc("Build the site into _site/")]
[private]
build:
    just _latticedb build

[doc("Build the site and serve it at http://lattice-database.localhost/")]
[private]
deploy:
    just _latticedb deploy

[doc("Print the tag for the next new record")]
[private]
tag:
    just _latticedb next-tag

[doc("Focused local model/schema gate.")]
[private]
test:
    PYTHONPATH="$HOME/research/src:src:/repos/sage-extensions/src" "$(just -f ~/ai-review-ci/justfiles/sage.just -d . _sage-python)" -m pytest tests/test_model.py tests/store/test_schema.py -q

[doc("CI-only constructor/serialization/publication integration. Mathematical correctness lives in preamble tests.")]
[private]
test-validation:
    PYTHONPATH="$HOME/research/src:src:/repos/sage-extensions/src" "$(just -f ~/ai-review-ci/justfiles/sage.just -d . _sage-python)" -m pytest tests/test_catalogue_schemas.py tests/test_corpus.py tests/test_genus.py tests/test_ge_generators.py tests/test_geometric.py tests/test_hashimoto.py tests/test_records.py tests/validation

[doc("Certification scheduling, failure triage and persistence on small specimens")]
[positional-arguments]
[private]
test-certification *ARGS:
    PYTHONPATH="$HOME/research/src:src:/repos/sage-extensions/src" "$(just -f ~/ai-review-ci/justfiles/sage.just -d . _sage-python)" -m pytest tests/test_genus.py tests/store/test_store_records.py tests/store/test_certify.py "$@"

[doc("Exercise archived-source importers and source-to-card collation; provenance only, not mathematical validation")]
[private]
test-source-intake:
    PYTHONPATH="$HOME/research/src:src:/repos/sage-extensions/src" "$(just -f ~/ai-review-ci/justfiles/sage.just -d . _sage-python)" -m pytest tests/test_bulk_sources.py tests/source_intake

[doc("List the tags that share a Gram tensor")]
[private]
duplicates:
    just _latticedb duplicates

[doc("Identify a previously unknown presentation by its ordered tensor")]
[private]
deduplicate tag gram:
    just _latticedb deduplicate {{tag}} --gram {{quote(gram)}}

[doc("MVP publication: inspect staged syntax only; model tests and architectural ownership rules run in CI, not at every commit.")]
[private]
test-commit:
    @just -f ~/ai-review-ci/justfiles/sage.just -d . test-commit

[doc("Publishing work does not wait for the database's test suite.")]
[private]
test-push:
    @just -f ~/ai-review-ci/justfiles/sage.just -d . test-push

[doc("Run the complete shared gate, including every source and corpus test, in CI.")]
[private]
test-ci:
    @just -f ~/ai-review-ci/justfiles/sage.just -d . test-ci

[doc("Detect coordinate conventions written in the database source (research CONTRIBUTING.md, OWN-24): coordinate operations belong to research's preamble/tensors/.")]
[private]
tensor-boundary:
    #!/usr/bin/env bash
    set -uo pipefail
    files=$(git ls-files 'src/*.py') || exit 1
    total=0
    for pattern in '$X.transpose()' '$X.T' '$X.matrix_action_right($$$A)' '$X.matrix_action_left($$$A)' '$X.einsum($$$A)' 'einsum($$$A)' '$X.matmul($$$A)' 'matmul($$$A)' '$X.dot($$$A)' '$X @ $Y'; do
        matches=$(ast-grep run --lang python --pattern "$pattern" --json $files)
        status=$?
        if [ "$status" -gt 1 ]; then
            echo "tensor-boundary scanner failed (status $status) for $pattern" >&2
            exit "$status"
        fi
        if ! findings=$(printf '%s\n' "$matches" | python3 -c '
    import json, sys
    for hit in json.load(sys.stdin):
        print("{}:{}: {}".format(hit["file"], hit["range"]["start"]["line"] + 1, hit["lines"].strip()))
    '); then
            echo "tensor-boundary could not read the matches for $pattern" >&2
            exit 1
        fi
        n=$(printf '%s\n' "$findings" | grep -c . || true)
        total=$((total + n))
        printf '%4d  %s\n' "$n" "$pattern"
        if [ "$n" -gt 0 ]; then
            printf '%s\n' "$findings" | head -40
        fi
    done
    if [ "$total" -gt 0 ]; then
        echo "$total suspected coordinate operations in src/: state the owned pullback, contraction, composition, inverse or application in research's preamble instead."
        exit 1
    fi
    echo "No prohibited syntax detected; categorical ownership still requires source review."

[doc("Run the scheduled whole-tree audit (semgrep and debt scans) through the central implementation.")]
[private]
ambient:
    @just -f ~/ai-review-ci/justfiles/sage.just -d . ambient

[doc("Install or refresh the OpenMath OS worker tools.")]
[private]
setup-openmath-os:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -e "$HOME/ai/.git" ]]; then
        git clone --depth 1 --single-branch --branch main https://github.com/dzackgarza/ai.git "$HOME/ai"
    else
        git -C "$HOME/ai" pull --ff-only
    fi
    REPO="$HOME/ai" just -f "$HOME/ai/justfile" setup-openmath-os

[doc("Run one Sage test file or an exact case in that file.")]
test-file file case="":
    @just -f ~/ai-review-ci/justfiles/sage.just -d . test-file {{quote(file)}} {{quote(case)}}

[doc("Query and collate the pinned DefLatDB definite genus census.")]
[private]
[positional-arguments]
deflatdb *ARGS:
    just _latticedb deflatdb "$@"
