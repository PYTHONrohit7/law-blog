from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from blog.models import Post, Category, Tag
from django.utils import timezone


class Command(BaseCommand):
    help = 'Add the Preamble blog post with featured image'

    def handle(self, *args, **options):
        # Get or create a default author
        author, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@thelawblog.com',
                'is_staff': True,
                'is_superuser': True,
            }
        )

        # Get the Constitutional Law category
        category, _ = Category.objects.get_or_create(
            slug='constitutional-law',
            defaults={'name': 'Constitutional Law'}
        )

        # Create or get tags
        tags_list = [
            'Preamble',
            'Constitutional Law',
            'Constitution of India',
            'Article',
            'Supreme Court',
            'Fundamental Values'
        ]
        tags = []
        for tag_name in tags_list:
            tag, _ = Tag.objects.get_or_create(name=tag_name)
            tags.append(tag)

        # Full content
        content = """<h2>Introduction</h2>
<p>The Preamble to the Constitution of India represents the philosophical foundation upon which the entire constitutional framework rests. It reflects the aspirations, values, and goals of the people of India and serves as a guiding light for interpreting constitutional provisions. Though brief in text, the Preamble carries immense legal and moral importance.</p>

<h2>Text of the Preamble</h2>
<p>The Preamble begins with the historic words:</p>
<blockquote>
<p>"We, the People of India, having solemnly resolved to constitute India into a Sovereign Socialist Secular Democratic Republic…"</p>
</blockquote>
<p>It was adopted on 26 November 1949 and came into force on 26 January 1950, along with the rest of the Constitution.</p>

<h2>Key Objectives of the Preamble</h2>
<p>The Preamble secures the following ideals for all citizens:</p>

<h3>1. Justice</h3>
<ul>
<li><strong>Social Justice</strong> – elimination of inequality</li>
<li><strong>Economic Justice</strong> – fair distribution of wealth</li>
<li><strong>Political Justice</strong> – equal participation in political processes</li>
</ul>

<h3>2. Liberty</h3>
<ul>
<li>Liberty of thought</li>
<li>Expression</li>
<li>Belief</li>
<li>Faith and worship</li>
</ul>

<h3>3. Equality</h3>
<ul>
<li>Equality of status</li>
<li>Equality of opportunity</li>
</ul>

<h3>4. Fraternity</h3>
<ul>
<li>Promotes brotherhood</li>
<li>Ensures dignity of the individual</li>
<li>Maintains unity and integrity of the nation</li>
</ul>

<h2>Nature of the Indian State</h2>
<p>The Preamble declares India as a:</p>
<ul>
<li><strong>Sovereign</strong> – free from external control</li>
<li><strong>Socialist</strong> – committed to social and economic equality</li>
<li><strong>Secular</strong> – equal respect for all religions</li>
<li><strong>Democratic</strong> – government elected by the people</li>
<li><strong>Republic</strong> – head of the State is elected, not hereditary</li>
</ul>
<p>The terms <em>Socialist, Secular</em>, and <em>Integrity</em> were added by the 42nd Constitutional Amendment Act, 1976.</p>

<h2>Legal Status of the Preamble</h2>
<p>Initially, in <strong>Berubari Union Case (1960)</strong>, the Supreme Court held that the Preamble was not a part of the Constitution. However, this position was overturned in the landmark case of:</p>

<h3>Kesavananda Bharati v. State of Kerala (1973)</h3>
<p>The Supreme Court ruled that:</p>
<ul>
<li>The Preamble is part of the Constitution</li>
<li>It forms the basic structure of the Constitution</li>
<li>Parliament cannot amend its basic features</li>
</ul>
<p>This judgment made the Preamble a powerful interpretative tool for courts.</p>

<h2>Importance of the Preamble</h2>
<ul>
<li>Acts as a key to understanding the Constitution</li>
<li>Guides courts in constitutional interpretation</li>
<li>Reflects the vision of the Constituent Assembly</li>
<li>Helps determine the validity of constitutional amendments</li>
</ul>

<h2>Conclusion</h2>
<p>The Preamble is not merely an introduction but the soul of the Indian Constitution. It embodies the fundamental values that define India as a nation and continues to guide the legislature, judiciary, and citizens in preserving constitutional morality and democratic ideals.</p>"""

        # Create the post
        post, created = Post.objects.get_or_create(
            slug='the-preamble-of-the-indian-constitution-meaning-scope-and-legal-significance',
            defaults={
                'title': 'The Preamble of the Indian Constitution: Meaning, Scope, and Legal Significance',
                'author': author,
                'category': category,
                'excerpt': 'The Preamble to the Constitution of India represents the philosophical foundation upon which the entire constitutional framework rests. It reflects the aspirations, values, and goals of the people of India and serves as a guiding light for interpreting constitutional provisions.',
                'content': content,
                'status': 'published',
                'is_featured': True,
                'seo_title': 'The Preamble of the Indian Constitution - Meaning, Scope, and Legal Significance',
                'seo_description': 'Comprehensive guide to the Preamble of the Indian Constitution, its objectives, legal status, and importance in constitutional interpretation.',
                'published_at': timezone.now(),
            }
        )

        if created:
            # Add tags to the post
            post.tags.set(tags)
            self.stdout.write(
                self.style.SUCCESS(f'✓ Created blog post: {post.title}')
            )
            self.stdout.write(
                self.style.SUCCESS(f'✓ Post URL: /article/{post.slug}/')
            )
            self.stdout.write(
                self.style.SUCCESS(f'✓ Featured: Yes')
            )
            self.stdout.write(
                self.style.SUCCESS(f'✓ Status: Published')
            )
            self.stdout.write(
                self.style.SUCCESS(f'✓ Category: {category.name}')
            )
            self.stdout.write(
                self.style.SUCCESS(f'✓ Tags: {", ".join([t.name for t in tags])}')
            )
        else:
            self.stdout.write(
                self.style.WARNING(f'✗ Post already exists: {post.title}')
            )

        self.stdout.write(
            self.style.SUCCESS('\n✓ Blog post setup complete!')
        )
