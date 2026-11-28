import PageHeader from '../components/PageHeader'
import Rows from '../components/Rows'
import Section from '../components/Section'
import Split from '../components/Split'
import TextLink from '../components/TextLink'
import { STATUS_NOTE, clearLines, governance } from '../data/content'

export default function AboutPage() {
  return (
    <>
      <PageHeader title="Who we are">
        <p>
          Kokka Foundation is a Pittsburgh nonprofit, started by people who build data tools and
          software for a living, to put those skills to work for the city.
        </p>
      </PageHeader>

      <Section tone="paper">
        <Split title="Kokka & Company: related, and separate">
          <div className="space-y-6 text-lg leading-relaxed">
            <p>
              The Foundation’s founders also run Kokka &amp; Company, a Pittsburgh technology consulting
              firm. The two are separate legal entities with separate boards, finances and email domains.
            </p>
            <p>
              Any work Kokka &amp; Company does for the Foundation is approved only by the Foundation’s
              independent directors, at or below fair market value, and only when it serves the
              Foundation’s charitable mission.
            </p>
            <p>
              Official Foundation correspondence only ever comes from a{' '}
              <strong className="font-semibold text-ink-heading">@kokkafoundation.org</strong> address.
            </p>
          </div>
        </Split>
      </Section>

      <Section tone="dark">
        <Split title="How we keep ourselves honest">
          <Rows rows={governance.map((g) => ({ title: g.title, body: g.body }))} />
        </Split>
      </Section>

      <Section tone="paper">
        <Split title="Lines we don’t cross">
          <Rows rows={clearLines.map((l) => ({ body: <span className="text-lg">{l}</span> }))} />
        </Split>
      </Section>

      <Section tone="dark">
        <Split title="Where things stand" intro={<TextLink to="/get-involved">Ways to support us</TextLink>}>
          <div className="space-y-6 text-lg leading-relaxed">
            <p>{STATUS_NOTE}</p>
            <p>Once we are recognized as exempt, we will publish our determination letter, annual filings and budget here.</p>
          </div>
        </Split>
      </Section>
    </>
  )
}
