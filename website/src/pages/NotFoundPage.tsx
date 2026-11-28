import PageHeader from '../components/PageHeader'
import TextLink from '../components/TextLink'

export default function NotFoundPage() {
  return (
    <PageHeader title="Nothing here">
      <p className="mb-8">That page doesn’t exist, or it has moved.</p>
      <TextLink to="/">Back to the home page</TextLink>
    </PageHeader>
  )
}
