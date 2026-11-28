import PageHeader from '../components/PageHeader'
import Section from '../components/Section'
import { CONTACT_EMAIL, HERO_VIDEO } from '../data/content'

// Mirrors kokkaco-sites LegalNotice.astro for a site with no form, no analytics and no
// embeds. If any of those are added, add their disclosure here (docs/legal-compliance.md).
const REVIEWED = '17 November 2026'

const sections = [
  {
    title: 'What this site collects',
    body: 'Nothing. This site has no contact form, no analytics, no advertising and no database. It does not track you, it does not build a profile of you, and it has no record that you visited. Email links open your own mail app; nothing passes through this site.',
  },
  {
    title: 'Cookies',
    body: 'This site sets no cookies at all, so there is nothing to consent to and no banner to dismiss.',
  },
  {
    title: 'Fonts and hosting',
    body: 'Typefaces are served from this site rather than from a font network, so loading a page does not announce your visit to a third party. The site is static files on Microsoft Azure, whose servers keep standard request logs as any web server does.',
  },
  {
    title: 'Copyright',
    body: `The text and images on this site are © ${REVIEWED.slice(-4)} Kokka Foundation, except the licensed footage credited below. They are not free to reuse. Ask first, at the address below.`,
  },
  {
    title: 'Who made this site',
    body: 'This site was designed and built by Ganges River Group, a DBA of Kokka & Company. Kokka Foundation is the organization it describes and is responsible for what is on it; the builder is named here so a visitor can tell the two apart.',
  },
  {
    title: 'Accessibility',
    body: 'This site aims at WCAG 2.2 AA: it works from the keyboard, respects a reduced motion setting, and works without JavaScript. If something here is hard to use, say so and it will be fixed. That is a bug, not a request.',
  },
]

const credits = HERO_VIDEO?.credits ?? []

export default function LegalPage() {
  return (
    <>
      <PageHeader title="Legal">
        <p>Privacy, cookies, copyright, credits and accessibility.</p>
      </PageHeader>
      <Section tone="paper">
        <div className="max-w-3xl space-y-12">
          {sections.map((s) => (
            <section key={s.title}>
              <h2 className="text-3xl font-serif font-normal text-ink-heading mb-4">{s.title}</h2>
              <p className="text-lg leading-relaxed">{s.body}</p>
            </section>
          ))}
          {credits.length > 0 && (
            <section>
              <h2 className="text-3xl font-serif font-normal text-ink-heading mb-4">Footage</h2>
              <p className="text-lg leading-relaxed mb-4">
                The film on the home page is stock footage of Pittsburgh, used under each source’s license. It shows
                the city, not people or work of the Foundation, and will be replaced with our own film.
              </p>
              <ul className="text-lg leading-relaxed space-y-2">
                {credits.map((c) => (
                  <li key={c.url}>
                    {c.clips[0].toUpperCase() + c.clips.slice(1)}: {c.author}, from{' '}
                    <a href={c.url} className="text-ink-accent underline underline-offset-4">{c.source}</a>, under {c.license}.
                  </li>
                ))}
              </ul>
            </section>
          )}
          <section>
            <h2 className="text-3xl font-serif font-normal text-ink-heading mb-4">Questions</h2>
            <p className="text-lg leading-relaxed">
              Anything on this page, including a request to remove something:{' '}
              <a href={`mailto:${CONTACT_EMAIL}`} className="text-ink-accent underline underline-offset-4">{CONTACT_EMAIL}</a>.
            </p>
            <p className="text-sm text-ink-muted mt-4">Last reviewed {REVIEWED}.</p>
          </section>
        </div>
      </Section>
    </>
  )
}
