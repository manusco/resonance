# Schema Types - Current Status (December 2026)

> Which Schema.org types to use, which are restricted, which are deprecated.

## Candidate types for matching visible content

### Core Business
- `Organization`, `LocalBusiness` (+ subtypes), `Service`

### Software & Products
- `SoftwareApplication`, `WebApplication`, `Product` (with Certification markup as of April 2025), `ProductGroup`, `Offer`

### Content
- `Article`, `BlogPosting`, `NewsArticle`, `DiscussionForumPosting`
- `Review`, `AggregateRating`

### Navigation & Structure
- `BreadcrumbList`, `WebSite`, `WebPage`

### People & Entities
- `Person`, `ProfilePage`, `ContactPage`

### Media
- `VideoObject`, `ImageObject`, `BroadcastEvent`, `Clip`, `SeekToAction`

### Other Active Types
- `Event`, `JobPosting`, `Course`, `SoftwareSourceCode`

---

## FAQPage

Google [retired FAQ rich results](https://developers.google.com/search/updates), including government and health sites. Valid markup can still serve another consumer. Keep useful questions visible and avoid promises about AI citations.

## Retired Google search features

| Type | Status | Date |
|------|--------|------|
| **HowTo** | Rich results removed | September 2023 |
| **SpecialAnnouncement** | Deprecated | July 31, 2025 |
| **CourseInfo** | Retired from rich results | June 2025 |
| **EstimatedSalary** | Retired from rich results | June 2025 |
| **LearningVideo** | Retired from rich results | June 2025 |
| **ClaimReview** | Retired from rich results | June 2025 |
| **VehicleListing** | Retired from rich results | June 2025 |
| **Practice Problem** | Retired from rich results | Late 2025 |
| **Dataset** | Retired from rich results | Late 2025 |

---

## Implementation Notes

### JSON-LD and JavaScript Rendering (December 2025)

Per Google's JS SEO guidance update: structured data injected via JavaScript may face delayed processing. For time-sensitive markup (especially Product, Offer), include JSON-LD in the initial server-rendered HTML.

### Graph Connectivity

The power of schema comes from **nesting** and **referencing** via `@id`:

**Weak** (disconnected nodes):
- A `Product` schema floating alone
- An `Organization` schema floating alone

**Strong** (connected graph):
- `Product` → `brand` → `Organization` (via `@id`)
- `Article` → `author` → `Person` → `worksFor` → `Organization`

### Validation Pipeline

1. Ensure valid JSON syntax (no trailing commas)
2. Validate with Google Rich Results Test
3. Monitor Search Console "Enhancements" tab for regression alerts
