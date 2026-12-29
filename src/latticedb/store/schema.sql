CREATE TABLE lattice (
    tag text COLLATE "C" PRIMARY KEY CHECK (tag ~ '^[0-9A-Z]{4,}$'),
    name text NOT NULL,
    latex text NOT NULL,
    aliases text[] NOT NULL,
    families text[] NOT NULL,
    rank integer CHECK (rank > 0),
    gram bytea,
    gram_digest bytea UNIQUE CHECK (octet_length(gram_digest) = 32),
    origin text,
    CHECK ((gram IS NULL) = (gram_digest IS NULL))
);
COMMENT ON COLUMN lattice.gram IS 'The ordered Gram tensor in the encoding of latticedb.presentation';
COMMENT ON COLUMN lattice.gram_digest IS 'SHA-256 of the canonical string of the tensor (corpus.gram_key), which does not depend on the encoding';
COMMENT ON COLUMN lattice.origin IS 'The sentences that a generator wrote on the source of the tensor. Prose of a person is in notes/<TAG>.md';

CREATE TABLE field (
    id smallint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name text NOT NULL UNIQUE
);
COMMENT ON TABLE field IS 'The names of computations without their tag: a stored field such as integral.genus_symbol, or a step such as derive';

CREATE TABLE provenance (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    statement text NOT NULL,
    EXCLUDE USING hash (statement WITH =)
);
COMMENT ON TABLE provenance IS 'The program or the citation behind a certificate';

CREATE TABLE result (
    tag text COLLATE "C" NOT NULL REFERENCES lattice,
    field smallint NOT NULL REFERENCES field,
    content json,
    matrices bytea[],
    digest bytea CHECK (octet_length(digest) = 32),
    provenance integer REFERENCES provenance,
    PRIMARY KEY (tag, field),
    CHECK ((digest IS NULL) = (provenance IS NULL)),
    CHECK (content IS NOT NULL OR digest IS NOT NULL),
    CHECK (matrices IS NULL OR content IS NOT NULL)
);
COMMENT ON TABLE result IS 'One value of a record with its certificate. A step without a value of its own, such as derive, has only the certificate';
COMMENT ON COLUMN result.content IS 'The value, in which {"matrix": i} stands for entry i of matrices, counted from 0';

CREATE TABLE relation (
    tag text COLLATE "C" NOT NULL REFERENCES lattice,
    position integer NOT NULL,
    related text COLLATE "C" NOT NULL,
    sentence text NOT NULL,
    PRIMARY KEY (tag, position)
);

CREATE TABLE reference (
    tag text COLLATE "C" NOT NULL REFERENCES lattice,
    position integer NOT NULL,
    citation text NOT NULL,
    url text,
    PRIMARY KEY (tag, position)
);

CREATE TABLE morphism (
    source text COLLATE "C" NOT NULL REFERENCES lattice,
    position integer NOT NULL,
    target text COLLATE "C" NOT NULL,
    name text NOT NULL,
    description text,
    matrix bytea NOT NULL,
    scale numeric CHECK (scale <> 0 AND scale = trunc(scale)),
    row_subdivisions integer[] NOT NULL,
    column_subdivisions integer[] NOT NULL,
    PRIMARY KEY (source, position)
);
CREATE INDEX ON morphism (target);

CREATE TABLE retired (
    tag text COLLATE "C" PRIMARY KEY,
    reason text NOT NULL,
    replaced_by text COLLATE "C"
);

CREATE TABLE trace (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    content text NOT NULL,
    EXCLUDE USING hash (content WITH =)
);
COMMENT ON TABLE trace IS 'The standard error of failed attempts, each text once';

CREATE TABLE computation (
    tag text COLLATE "C" NOT NULL,
    field smallint NOT NULL REFERENCES field,
    disposition text NOT NULL CHECK (disposition IN ('open', 'retry', 'resolved')),
    notes text[] NOT NULL,
    PRIMARY KEY (tag, field)
);
COMMENT ON TABLE computation IS 'The triage of a computation that failed at least once. A member of a family has computations before it has a row in lattice';

CREATE TABLE attempt (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    tag text COLLATE "C" NOT NULL,
    field smallint NOT NULL REFERENCES field,
    input bytea NOT NULL CHECK (octet_length(input) = 32),
    seconds double precision NOT NULL CHECK (seconds >= 0),
    lost boolean NOT NULL DEFAULT false,
    killed_by text,
    peak_bytes bigint,
    limit_bytes bigint,
    gram bytea,
    reason text,
    trace integer REFERENCES trace,
    recorded_at timestamptz,
    run_url text,
    database_revision text,
    research_revision text,
    CHECK (num_nonnulls(gram, reason, trace, recorded_at) IN (0, 4))
);
COMMENT ON TABLE attempt IS 'One run of a computation that stored no result. Without a reason it was interrupted and is not yet triaged';
COMMENT ON COLUMN attempt.input IS 'SHA-256 over the name of the computation and the Gram tensor';
CREATE UNIQUE INDEX ON attempt (tag, field) WHERE reason IS NULL;
CREATE INDEX ON attempt (tag, field);
