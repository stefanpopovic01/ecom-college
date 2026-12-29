import { useRef, useState, type FormEvent } from "react";
import { Link, useSearchParams } from "react-router";

import { useCan } from "../auth/staff";
import listStyles from "../components/ListPage.module.css";
import { PageHeader } from "../components/PageHeader";
import { ApiError } from "../lib/api/query";
import { formatDateTime } from "../lib/format";

import {
  useDecideReview,
  useReviews,
  useReviewSummary,
  type Decision,
  type Review,
  type ReviewFilters,
  type ReviewStatus,
} from "./queries";
import styles from "./Reviews.module.css";

const PAGE_SIZE = 24; // the API's PAGE_SIZE (backend/core/settings.py)

// The tabs: the address value, the API's status, the label, and what an empty tab says.
const TABS: { value: string | null; status: ReviewStatus; label: string; empty: string }[] = [
  { value: null, status: "pending", label: "Čekaju odobrenje", empty: "Nijedna recenzija ne čeka odobrenje." },
  { value: "objavljene", status: "approved", label: "Objavljene", empty: "Još nema objavljenih recenzija." },
  { value: "odbijene", status: "rejected", label: "Odbijene", empty: "Nema odbijenih recenzija." },
];

/** The address's ?... -> filters, like the other lists: refresh and the back button keep them. */
function readFilters(params: URLSearchParams): ReviewFilters {
  const tab = TABS.find((option) => option.value === params.get("status")) ?? TABS[0];
  const page = Number(params.get("strana"));
  return {
    status: tab.status,
    search: params.get("pretraga") ?? "",
    page: Number.isInteger(page) && page > 1 ? page : 1,
  };
}

function writeFilters(filters: ReviewFilters) {
  const params = new URLSearchParams();
  const tab = TABS.find((option) => option.status === filters.status);
  if (tab?.value) params.set("status", tab.value);
  if (filters.search) params.set("pretraga", filters.search);
  if (filters.page > 1) params.set("strana", String(filters.page));
  return params;
}

/** /recenzije: what customers wrote. The shop shows a review only after someone approves it here. */
export function ReviewsPage() {
  const [params, setParams] = useSearchParams();
  const filters = readFilters(params);
  const reviews = useReviews(filters);
  const summary = useReviewSummary();
  const decide = useDecideReview();
  const [message, setMessage] = useState<{ text: string; failed: boolean } | null>(null);
  const messageRef = useRef<HTMLParagraphElement>(null);

  function update(changes: Partial<ReviewFilters>) {
    const page = "page" in changes ? (changes.page ?? 1) : 1;
    setMessage(null);
    setParams(writeFilters({ ...filters, ...changes, page }));
  }

  function onSearch(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    update({ search: String(new FormData(event.currentTarget).get("pretraga") ?? "").trim() });
  }

  async function onDecide(review: Review, decision: Decision) {
    setMessage(null);
    try {
      await decide.mutateAsync({ review, decision });
      setMessage({
        text: `Recenzija kupca ${review.customer_name} je ${decision === "approve" ? "objavljena" : "odbijena"}.`,
        failed: false,
      });
    } catch (error) {
      const changed = error instanceof ApiError && error.code === "review_changed";
      setMessage({
        text: changed
          ? "Kupac je u međuvremenu izmenio recenziju. Pročitajte novi tekst pa odlučite."
          : "Odluka nije sačuvana. Pokušajte ponovo.",
        failed: true,
      });
    }
    // The review leaves this tab and its buttons with it: focus goes to what happened.
    messageRef.current?.focus();
  }

  const tab = TABS.find((option) => option.status === filters.status)!;
  const pages = reviews.data ? Math.max(1, Math.ceil(reviews.data.count / PAGE_SIZE)) : 1;

  return (
    <>
      <PageHeader title="Recenzije" />

      <nav aria-label="Status recenzija" className={listStyles.tabs}>
        {TABS.map((option) => (
          <Link
            key={option.status}
            to={`?${writeFilters({ ...filters, status: option.status, page: 1 })}`}
            className={listStyles.tab}
            aria-current={option === tab ? "page" : undefined}
            onClick={() => setMessage(null)}
          >
            {option.label}{" "}
            {summary.data && <span className={listStyles.count}>{summary.data[option.status]}</span>}
          </Link>
        ))}
      </nav>

      <div className={listStyles.filters}>
        <form role="search" onSubmit={onSearch} className={listStyles.search} key={filters.search}>
          <label className="field">
            Pretraga
            <input
              name="pretraga"
              type="search"
              defaultValue={filters.search}
              placeholder="Proizvod, kupac, email ili tekst"
              className="input"
            />
          </label>
          <button type="submit" className="button">
            Traži
          </button>
        </form>
        {filters.search && (
          <button type="button" className={listStyles.reset} onClick={() => update({ search: "" })}>
            Poništi pretragu
          </button>
        )}
      </div>

      <p role="status" ref={messageRef} tabIndex={-1} className={message?.failed ? styles.failed : styles.message}>
        {message?.text}
      </p>

      {reviews.isPending ? (
        <ListSkeleton />
      ) : reviews.isError ? (
        reviews.error instanceof ApiError && reviews.error.status === 404 ? (
          <div className={listStyles.empty}>
            <p>Ova strana više ne postoji.</p>
            <button type="button" className="button" onClick={() => update({ page: 1 })}>
              Na prvu stranu
            </button>
          </div>
        ) : (
          <div className={listStyles.empty} role="alert">
            <p>Recenzije trenutno ne mogu da se učitaju.</p>
            <button type="button" className="button" onClick={() => void reviews.refetch()}>
              Pokušaj ponovo
            </button>
          </div>
        )
      ) : reviews.data.results.length === 0 ? (
        <div className={listStyles.empty}>
          <p>{filters.search ? `Nijedna recenzija ne odgovara pretrazi „${filters.search}”.` : tab.empty}</p>
        </div>
      ) : (
        <>
          <ul className={`${styles.list} ${reviews.isPlaceholderData ? listStyles.stale : ""}`}>
            {reviews.data.results.map((review) => (
              <ReviewRow key={review.id} review={review} busy={decide.isPending} onDecide={onDecide} />
            ))}
          </ul>
          {pages > 1 && (
            <nav aria-label="Strane" className={listStyles.pager}>
              <button
                type="button"
                className="button"
                disabled={filters.page <= 1}
                onClick={() => update({ page: filters.page - 1 })}
              >
                Prethodna
              </button>
              <span>
                Strana {filters.page} od {pages}
              </span>
              <button
                type="button"
                className="button"
                disabled={filters.page >= pages}
                onClick={() => update({ page: filters.page + 1 })}
              >
                Sledeća
              </button>
            </nav>
          )}
        </>
      )}
    </>
  );
}

type RowProps = { review: Review; busy: boolean; onDecide: (review: Review, decision: Decision) => void };

function ReviewRow({ review, busy, onDecide }: RowProps) {
  const can = useCan();
  const mayDecide = can("reviews.moderate_reviews");
  const about = `${review.customer_name}, ${review.product_name}`;
  const rejectLabel = review.status === "approved" ? "Povuci" : "Odbij";

  return (
    <li className={styles.review}>
      <div className={styles.content}>
        <p className={styles.head}>
          <span role="img" aria-label={`Ocena ${review.rating} od 5`} className={styles.stars}>
            {"★".repeat(review.rating)}
            <span className={styles.starsOff}>{"★".repeat(5 - review.rating)}</span>
          </span>
          {can("catalog.view_product") ? (
            <Link to={`/proizvodi/${review.product}`} className={styles.product}>
              {review.product_name}
            </Link>
          ) : (
            <span className={styles.product}>{review.product_name}</span>
          )}
        </p>
        <p className={styles.text}>{review.text}</p>
        <p className={styles.muted}>
          {review.customer_name} ({review.customer_email}), {formatDateTime(review.submitted_at)}
          {review.moderated_at && (
            <>
              <br />
              {review.status === "approved" ? "Objavljeno" : "Odbijeno"} {formatDateTime(review.moderated_at)}
              {review.moderated_by && `, ${review.moderated_by}`}
            </>
          )}
        </p>
      </div>
      {mayDecide && (
        <div className={styles.actions}>
          {review.status !== "approved" && (
            <button
              type="button"
              className="button button-primary"
              aria-label={`Odobri: ${about}`}
              disabled={busy}
              onClick={() => onDecide(review, "approve")}
            >
              Odobri
            </button>
          )}
          {review.status !== "rejected" && (
            <button
              type="button"
              className="button button-danger"
              aria-label={`${rejectLabel}: ${about}`}
              disabled={busy}
              onClick={() => onDecide(review, "reject")}
            >
              {rejectLabel}
            </button>
          )}
        </div>
      )}
    </li>
  );
}

function ListSkeleton() {
  return (
    <div aria-busy="true" aria-label="Učitavanje recenzija" className={styles.skeleton}>
      {Array.from({ length: 4 }, (_, index) => (
        <span key={index} />
      ))}
    </div>
  );
}
