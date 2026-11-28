import PageHeader from '../components/PageHeader'
import Rows from '../components/Rows'
import Section from '../components/Section'
import Split from '../components/Split'
import { CONTACT_EMAIL, DONATE_URL, ways } from '../data/content'

export default function GetInvolvedPage() {
  return (
    <>
      <PageHeader title="Ways to take part">
        <p>We are a small organization, and this is where help makes the biggest difference right now.</p>
      </PageHeader>

      <Section tone="paper">
        <Rows
          rows={ways.map((w) => ({
            title: w.title,
            body: w.body,
            href: w.donate && DONATE_URL ? DONATE_URL : `mailto:${CONTACT_EMAIL}?subject=${encodeURIComponent(w.subject)}`,
          }))}
        />
      </Section>

      <Section tone="dark">
        <Split title="Write to us">
          <a href={`mailto:${CONTACT_EMAIL}`} className="text-2xl md:text-3xl font-serif text-ink-accent border-b border-ink-accent/40 pb-1 transition-colors hover:border-ink-accent break-all">
            {CONTACT_EMAIL}
          </a>
        </Split>
      </Section>
    </>
  )
}
