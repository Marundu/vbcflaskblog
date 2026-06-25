"""
Avocado sample content seeder: longer copy, idempotent, refreshable, and clearable.
Keep heavy logic out of cli.py.
"""
from datetime import datetime, timezone
from typing import Tuple, List, Dict

import click
from flask.cli import with_appcontext
from slugify import slugify

from extensions import db
from models import Post, PostStatus


def _posts_payload() -> List[Dict]:
    """Return the 12 rich avocado posts with deterministic slugs."""
    return [
        # FOUNDATION POSTS (1-2)
        # 1
        {
            "title": "Botanically, the avocado is a berry",
            "slug": slugify("Botanically, the avocado is a berry", lowercase=True),
            "body": (
                "Surprise: botanically the avocado is a **single-seeded berry**. "
                "Yes, that puts it in the same broad club as blueberries.\n\n"
                "**What that means**\n"
                "- Fleshy pericarp (the edible bit) around one seed.\n"
                "- The pit is a seed, not sacred geology. Please stop knife-flexing around it.\n\n"
                "Deploy this fact at brunch to start a small, wholesome argument."
            ),
        },
        # 2
        {
            "title": "Avocados were domesticated in south-central Mexico",
            "slug": slugify("Avocados were domesticated in south-central Mexico", lowercase=True),
            "body": (
                "People in Mesoamerica have cultivated avocados for **thousands of years**. "
                "Global logistics simply converted a regional staple into a worldwide personality trait.\n\n"
                "**Today's producers**: Mexico, Peru, Colombia, Chile, California—plus newcomers in Africa. "
                "Many climates, one obsession."
            ),
        },
        # CULTIVAR SECTION (3-27)
        # 3 - Hass
        {
            "title": "Hass: Grocery Aisle Tyrant",
            "slug": slugify("Hass: Grocery Aisle Tyrant", lowercase=True),
            "body": (
                "Every pebbled black Hass avocado traces directly to one 1920s California mother tree planted by Rudolph Hass. "
                "Thick, durable skin survives global shipping, 18-24% oil content delivers perfect creaminess, and the black-ripe color change gives clear ripeness signals. "
                "Controls 95% of supermarket sales worldwide because it beats every competitor on logistics, taste, AND shelf appeal. "
                "The Beyoncé of fruit."
            ),
        },
        # 4 - Fuerte
        {
            "title": "Fuerte: Green Ghost Loser",
            "slug": slugify("Fuerte: Green Ghost Loser", lowercase=True),
            "body": (
                "The 1920s pre-Hass champion with smooth pear-green skin that *stays green when ripe*, confusing everyone. "
                "Mild nutty flavor, delicate flesh bruises during shipping, lower oil content yields less cream. "
                "Beautiful to look at, hell to commercialize—Darwin awarded it B-league status behind Hass dominance."
            ),
        },
        # 5 - Bacon
        {
            "title": "Bacon: Marketing Beats Taste",
            "slug": slugify("Bacon: Marketing Beats Taste", lowercase=True),
            "body": (
                "Named after California farmer James Bacon (not the pork product). "
                "Type B pollinator for Hass orchards with light, watery flesh and low oil. "
                "Shiny green skin, mild flavor that disappears in guacamole. "
                "The name generates more brunch orders than the actual eating experience ever could."
            ),
        },
        # 6 - Zutano
        {
            "title": "Zutano: Avocado Intern",
            "slug": slugify("Zutano: Avocado Intern", lowercase=True),
            "body": (
                "Glossy green skin, low-fat, nearly flavorless flesh—avocado agriculture's seltzer water equivalent. "
                "Exists primarily as Type B pollinator for Hass trees in commercial orchards, not table fruit. "
                "Shiny appearance fools casual shoppers until the first bland bite lands."
            ),
        },
        # 7 - Pinkerton
        {
            "title": "Pinkerton: Underrated Pear Perfection",
            "slug": slugify("Pinkerton: Underrated Pear Perfection", lowercase=True),
            "body": (
                "Elongated pear shape hides superior flesh-to-pit ratio and skin that slips off like it's late for an appointment. "
                "High-desert grower delivering velvet texture, excellent flavor. "
                "Holds just 2% market share because \"pear-shaped avocado\" triggers consumer confusion at the produce aisle."
            ),
        },
        # 8 - Reed
        {
            "title": "Reed: Round Cream King",
            "slug": slugify("Reed: Round Cream King", lowercase=True),
            "body": (
                "Looks like a green tennis ball but packs unmatched nutty creaminess with tiny pits maximizing edible yield. "
                "Chefs' secret weapon; supermarkets reject the round shape because it destroys pallet-stacking algorithms. "
                "Substance crushes shelf-appeal every time."
            ),
        },
        # 9 - Lamb Hass
        {
            "title": "Lamb Hass: Desert Climate Warrior",
            "slug": slugify("Lamb Hass: Desert Climate Warrior", lowercase=True),
            "body": (
                "Heat-tolerant Hass mutation bred for 43°C Australian and Israeli summers where regular Hass trees melt. "
                "Identical pebbled skin, creaminess, black ripening—same perfection, better survival. "
                "Climate adaptation doing the heavy lifting."
            ),
        },
        # 10 - Gwen
        {
            "title": "Gwen: Compact Cream Machine",
            "slug": slugify("Gwen: Compact Cream Machine", lowercase=True),
            "body": (
                "Mini-Hass clone packing richer oil content and smaller seeds into smaller fruit. "
                "Perfect buttery flavor rejected by supermarkets because the compact size \"won't stack right\" in shipping containers. "
                "Taste innovation loses to logistics Tetris."
            ),
        },
        # 11 - Sharwil
        {
            "title": "Sharwil: Quarantined Hawaiian Royalty",
            "slug": slugify("Sharwil: Quarantined Hawaiian Royalty", lowercase=True),
            "body": (
                "Hawaiian cultivar blending butter texture with hazelnut notes and grassier finish. "
                "Richer 22%+ oil content than Hass. "
                "U.S. mainland import bans keep this gem prisoner on the islands—fruit quarantine's greatest tragedy."
            ),
        },
        # 12 - Holiday
        {
            "title": "Holiday: Festive Timing Specialist",
            "slug": slugify("Holiday: Festive Timing Specialist", lowercase=True),
            "body": (
                "Small trees produce high yields ripening precisely Thanksgiving through New Year's, solving the winter avocado drought. "
                "Reliable flesh quality, perfect for holiday charcuterie. "
                "Someone at the breeding lab timed this for your December entertaining."
            ),
        },
        # 13 - Mexicola
        {
            "title": "Mexicola: Purple Egg Exotic",
            "slug": slugify("Mexicola: Purple Egg Exotic", lowercase=True),
            "body": (
                "Chicken-egg-sized with nearly edible black-purple skin and intense buttery flesh. "
                "Occasionally produces freak seedless \"cucumber avocados\" from pollination glitches. "
                "1910s Pasadena origin despite the Mexican name—collector's darling."
            ),
        },
        # 14 - Brogden
        {
            "title": "Brogden: Florida Frost Fighter",
            "slug": slugify("Brogden: Florida Frost Fighter", lowercase=True),
            "body": (
                "Florida hybrid with dark purple skin surviving light frosts that kill Hass trees. "
                "Decent creaminess but peeling resembles defusing a fruit bomb. "
                "Local growers' survival pick; commercial distributors never call back."
            ),
        },
        # 15 - Rincon
        {
            "title": "Rincon: Santa Barbara Stealth Player",
            "slug": slugify("Rincon: Santa Barbara Stealth Player", lowercase=True),
            "body": (
                "California central coast winter avocado complementing Hass seasonality. "
                "Reliable yields, smooth flesh, adopted by Mexican commercial growers too. "
                "Under-the-radar workhorse staying out of the spotlight."
            ),
        },
        # 16 - Ettinger
        {
            "title": "Ettinger: Israeli Diplomatic Choice",
            "slug": slugify("Ettinger: Israeli Diplomatic Choice", lowercase=True),
            "body": (
                "Bright green skin, massive pits, universally mild flavor offending nobody. "
                "Large fruit size, steady Mediterranean yields. "
                "Type A reliability for international shipping—the United Nations of avocados."
            ),
        },
        # 17 - Monroe
        {
            "title": "Monroe: 1kg Florida Cream Brick",
            "slug": slugify("Monroe: 1kg Florida Cream Brick", lowercase=True),
            "body": (
                "South Florida heavyweight tipping 1-1.5kg with firm flesh and rich oil content. "
                "Thrives in humidity, resists shipping damage. "
                "Built for restaurant guacamole vats, not single brunch servings."
            ),
        },
        # 18 - Pryor/Del Rio
        {
            "title": "Pryor/Del Rio: Texas Heat Beast",
            "slug": slugify("Pryor/Del Rio: Texas Heat Beast", lowercase=True),
            "body": (
                "Texas Rio Grande Valley survivor handling 38°C summers. "
                "Medium-sized nutty fruit with short May-June season. "
                "Local orchards keep production in-state—Texas doesn't export what Texas wants to eat."
            ),
        },
        # 19 - Criollo
        {
            "title": "Criollo: Ecuador Street Authenticity",
            "slug": slugify("Criollo: Ecuador Street Authenticity", lowercase=True),
            "body": (
                "Smooth lime-green skin, oversized pits, low oil content street vendor staple. "
                "Never commercialized, never pasteurized, never Instagram-famous. "
                "Pure market authenticity that defies global supply chains."
            ),
        },
        # 20 - Pautena
        {
            "title": "Pautena: Ecuador Mountain Micro",
            "slug": slugify("Pautena: Ecuador Mountain Micro", lowercase=True),
            "body": (
                "Paute region golf-ball-sized black avocados with dense, sticky flesh. "
                "Hyper-local mountain fruit existing nowhere else on earth. "
                "Village bakery authenticity in fruit form."
            ),
        },
        # 21 - Lula
        {
            "title": "Lula: Florida Green Workhorse",
            "slug": slugify("Lula: Florida Green Workhorse", lowercase=True),
            "body": (
                "Classic pear-shaped green skin, excellent shipping durability. "
                "Pre-Hass Florida Type B pollinator still grinding in modern orchards. "
                "Reliability over flash every time."
            ),
        },
        # 22 - Choquette
        {
            "title": "Choquette: Florida Giant Water Bomb",
            "slug": slugify("Choquette: Florida Giant Water Bomb", lowercase=True),
            "body": (
                "South Florida 1-2kg monsters with thin green skin and watery flesh. "
                "Local legend since 1920s loving humidity, hating long-distance shipping. "
                "The Florida Man energy of the avocado world."
            ),
        },
        # 23 - Nabal
        {
            "title": "Nabal: Spanish Late-Season Giant",
            "slug": slugify("Nabal: Spanish Late-Season Giant", lowercase=True),
            "body": (
                "Pear-shaped Spanish heavyweight with smooth dark skin wrapping sweet, rich flesh. "
                "Excellent late-season shipper for European markets. "
                "Iberian avocado aristocracy working Mediterranean fields."
            ),
        },
        # 24 - Ardith
        {
            "title": "Ardith: 1940s California Survivor",
            "slug": slugify("Ardith: 1940s California Survivor", lowercase=True),
            "body": (
                "Smooth green skin and rich flavor from 1940s breeding lost to Hass supermarket takeover. "
                "Still survives in backyard California groves. "
                "Commercial Darwinism's honorable mention."
            ),
        },
        # 25 - Wurtz
        {
            "title": "Wurtz (Little Cado): Patio Royalty",
            "slug": slugify("Wurtz (Little Cado): Patio Royalty", lowercase=True),
            "body": (
                "Dwarf tree producing golf-ball-sized fruit perfect for urban containers. "
                "Mild steady flavor regardless of pot size. "
                "Balcony growers' secret weapon when yard space disappears."
            ),
        },
        # 26 - Mexicola Grande
        {
            "title": "Mexicola Grande: Purple Scale-Up",
            "slug": slugify("Mexicola Grande: Purple Scale-Up", lowercase=True),
            "body": (
                "Mexicola template scaled to small-pear dimensions maintaining purple-black skin and rich oil content. "
                "Cold-hardy ornamental tree bonus. "
                "Little brother found the gym."
            ),
        },
        # 27 - Oro Negro
        {
            "title": "Oro Negro: Florida Black Gold",
            "slug": slugify("Oro Negro: Florida Black Gold", lowercase=True),
            "body": (
                "\"Black gold\" delivers with dark skin and genuinely buttery flesh. "
                "Florida hybrid resisting root rot better than most. "
                "Name matches the premium reality."
            ),
        },
        # ECONOMICS & LOGISTICS (28-53)
        # 28
        {
            "title": "€2 Billion Toast Tax",
            "slug": slugify("€2 Billion Toast Tax", lowercase=True),
            "body": (
                "Millennials turned avocados into €2 billion/year \"avocado toast\" real estate agent ammunition. "
                "Wholesale reality: €0.45/kg in 1990s → €2.25/kg today. "
                "Your €18 brunch bill reflects Mexican supply chains + California logistics, not oat milk lattes. "
                "Blame the 3,200km pipeline, not your spending habits."
            ),
        },
        # 29
        {
            "title": "Mexico: 80% World Supply Boss",
            "slug": slugify("Mexico: 80% World Supply Boss", lowercase=True),
            "body": (
                "Mexico pumps 2.2 million metric tons yearly—80% global production—from Michoacán's 140,000 hectares. "
                "Cartel documentaries paint farmers narco-adjacent; truth is 90% smallholder families shipping \"green gold\" bullet-hole free. "
                "Your €2 guac funds legitimate agriculture 8,000km away."
            ),
        },
        # 30
        {
            "title": "Bee Rental Cartels",
            "slug": slugify("Bee Rental Cartels", lowercase=True),
            "body": (
                "Avocado monocrops obliterate native pollinators, forcing orchards to rent €180 honeybee hives per season. "
                "Commercial apiaries truck 500,000 hives cross-country every spring because no bees = no avocados. "
                "Your €3 toast runs on caffeine-addicted insect mercenaries."
            ),
        },
        # 31
        {
            "title": "13,000-Year Mammoth Snack",
            "slug": slugify("13,000-Year Mammoth Snack", lowercase=True),
            "body": (
                "Pleistocene hunters foraged 5cm-diameter avocado seeds 13,000 years ago. "
                "Mesoamericans selectively bred smaller pits, creamier flesh over millennia. "
                "Fruit ignored by cavemen now commands €20 brunch menus worldwide. "
                "Human taste preferences rewrote botany."
            ),
        },
        # 32
        {
            "title": "70-Liter Water Wars",
            "slug": slugify("70-Liter Water Wars", lowercase=True),
            "body": (
                "Chile's Atacama-adjacent valleys gulp ~70 liters per avocado; California's drip irrigation slashes 30% via soil sensors. "
                "Responsible growers exist alongside extractive ones—nuance dies while \"water vampire\" headlines trend. "
                "Your toast pays both bills."
            ),
        },
        # 33
        {
            "title": "€92 Million Frost Apocalypse",
            "slug": slugify("€92 Million Frost Apocalypse", lowercase=True),
            "body": (
                "California's 2013 freeze dropped to -4°C overnight, killing 70% of crops across 30,000 hectares. "
                "Retail spiked to €3 each while insurers cut €92 million checks. "
                "One cold night proved \"tropical\" avocados aren't California-proof."
            ),
        },
        # 34
        {
            "title": "320% Price Spike",
            "slug": slugify("320% Price Spike", lowercase=True),
            "body": (
                "2017-2019: wholesale €1.35/kg → €4.75/kg in 18 months. "
                "Mexican export caps + California drought squeezed supply while demand climbed 25% yearly. "
                "Your €18 avocado toast quietly became €32. "
                "Supply chains gonna supply-chain."
            ),
        },
        # 35
        {
            "title": "€27/kg Luxury Chaos",
            "slug": slugify("€27/kg Luxury Chaos", lowercase=True),
            "body": (
                "2020 Australia: pandemic + Queensland cyclone + panic buying = €27/kg single Hass at Woolworths. "
                "Not black truffles, not wagyu—just basic fruit caught in perfect-storm logistics Armageddon."
            ),
        },
        # 36
        {
            "title": "3,200km Global Pipeline",
            "slug": slugify("3,200km Global Pipeline", lowercase=True),
            "body": (
                "Michoacán harvest → Los Angeles ports = 3,200km, 10-14 days climate-controlled containers at 7°C. "
                "Your \"farm fresh\" €2 guac traveled farther than most transatlantic flights while staying unripe."
            ),
        },
        # 37
        {
            "title": "Kesar: India's 1kg Giants",
            "slug": slugify("Kesar: India's 1kg Giants", lowercase=True),
            "body": (
                "Gujarat's Kesar avocados hit 1-2kg with paper-thin skin eaten fresh with chili-salt by street vendors. "
                "Export bans + 2% oil content keep them regional secret while world chases 20%+ creamers."
            ),
        },
        # 38
        {
            "title": "Great Avocado Heist",
            "slug": slugify("Great Avocado Heist", lowercase=True),
            "body": (
                "2019 California: €6 million unripe Hass stolen from Oxnard packing plants. "
                "Night raids with refrigerated semis, thieves vanished into Central Valley. "
                "Your €2 fruit briefly funded organized produce crime."
            ),
        },
        # 39
        {
            "title": "Avocado Hand ER Crisis",
            "slug": slugify("Avocado Hand ER Crisis", lowercase=True),
            "body": (
                "U.S. hospitals log ~6,000 \"avocado hand\" cases yearly—people stabbing palms chasing perfect pit removal. "
                "Halve lengthwise, twist apart, *spoon* pit out. "
                "Your thumb isn't a cutting board, your €200 ER co-pay isn't brunch money."
            ),
        },
        # 40
        {
            "title": "Guac's Global Mashup",
            "slug": slugify("Guac's Global Mashup", lowercase=True),
            "body": (
                "Tomatoes (Andean), lime (Asian), onion (Central Asian), cilantro (Mediterranean), chili (Mesoamerican), garlic (Central Asian)—guacamole mashes 500 years of Columbian Exchange into €8 bowl. "
                "Your chips dip into globalization."
            ),
        },
        # 41
        {
            "title": "Daily U.S.: 227,000kg",
            "slug": slugify("Daily U.S.: 227,000kg", lowercase=True),
            "body": (
                "Americans smash 227,000kg daily—68 million avocados, enough green cream to fill 20 Olympic swimming pools yearly. "
                "68 billion calories flow through blenders and toasters annually."
            ),
        },
        # 42
        {
            "title": "400 Frost-Free Days",
            "slug": slugify("400 Frost-Free Days", lowercase=True),
            "body": (
                "Commercial trees demand 400 consecutive frost-free days above 0°C. "
                "One 24-hour -2°C snap kills flowers, sets farmers back 2 years. "
                "Your €2 brunch runs on perfect weather roulette."
            ),
        },
        # 43
        {
            "title": "€1.5 Billion Cartel Tax",
            "slug": slugify("€1.5 Billion Cartel Tax", lowercase=True),
            "body": (
                "Michoacán cartels extort €1.5 billion yearly from farmers—30% of Mexico's total production value. "
                "\"Green gold\" funds AK-47s alongside legitimate €22 billion exports."
            ),
        },
        # 44
        {
            "title": "10-Year Tree Investment",
            "slug": slugify("10-Year Tree Investment", lowercase=True),
            "body": (
                "Grafted saplings cost €35-70 each, 3-5 years to first fruit, peak production year 10. "
                "4-hectare orchard = €140,000 upfront bet on your €2.25/kg willingness to pay."
            ),
        },
        # 45
        {
            "title": "Hass Patent Expired",
            "slug": slugify("Hass Patent Expired", lowercase=True),
            "body": (
                "Rudolph Hass patented his tree 1935, expired 1959. "
                "Anyone can legally propagate since. "
                "One backyard tree = infinite free avocados after 5 years patience."
            ),
        },
        # 46
        {
            "title": "500+ Wild Varieties",
            "slug": slugify("500+ Wild Varieties", lowercase=True),
            "body": (
                "Botanical collections preserve 500+ Mexican-Peruvian landraces. "
                "Most taste weird, bruise easily, yield poorly. "
                "Commercial 25 varieties dominate because evolution favors €2 shelf stability over flavor adventures."
            ),
        },
        # 47
        {
            "title": "34% Annual Volume Growth",
            "slug": slugify("34% Annual Volume Growth", lowercase=True),
            "body": (
                "Global consumption climbs 34% yearly. "
                "Mexico can't keep up—Peru/Colombia grabbed 25% market share since 2020. "
                "Your toast created new avocado empires."
            ),
        },
        # 48
        {
            "title": "€22 Billion Export Empire",
            "slug": slugify("€22 Billion Export Empire", lowercase=True),
            "body": (
                "Mexico's 2025 avocado exports hit €22 billion from 2.2 million tons. "
                "Single fruit funds regional economies larger than some African nations' GDPs."
            ),
        },
        # 49
        {
            "title": "2,000 Liters/Tree Summer Thirst",
            "slug": slugify("2,000 Liters/Tree Summer Thirst", lowercase=True),
            "body": (
                "Mature Hass trees drink 2,000 liters water annually during California peak summer. "
                "Drip irrigation delivers surgically while valleys go dry."
            ),
        },
        # 50
        {
            "title": "7-Month Harvest Windows",
            "slug": slugify("7-Month Harvest Windows", lowercase=True),
            "body": (
                "Michoacán's main season runs July-February (7 months), California April-July (4 months). "
                "Staggered harvests keep €2 avocados flowing year-round through global handoffs."
            ),
        },
        # 51
        {
            "title": "€300 Million U.S. Insurance Pool",
            "slug": slugify("€300 Million U.S. Insurance Pool", lowercase=True),
            "body": (
                "California avocado growers insure €300 million crop value yearly against frost, wind, drought. "
                "One bad season = mass payouts while brunch prices spike 200%."
            ),
        },
        # 52
        {
            "title": "160kg/Tree Peak Yield",
            "slug": slugify("160kg/Tree Peak Yield", lowercase=True),
            "body": (
                "Peak Hass trees produce 160kg fruit yearly from 500 avocados. "
                "One hectare = 200 trees = 32 metric tons. "
                "Your €2 fruit scales to industrial agriculture."
            ),
        },
        # 53
        {
            "title": "Rejected 30% Bruise Rate",
            "slug": slugify("Rejected 30% Bruise Rate", lowercase=True),
            "body": (
                "30% of harvested avocados bruise/damage during 3,200km journey. "
                "Packing plants reject €500 million worth annually. "
                "Your \"perfect\" €2 avo survived the gauntlet."
            ),
        },
    ]


def upsert_avocado_posts(refresh: bool = False) -> Tuple[int, int, int]:
    """
    Create/update the avocado posts.
    Returns (added, updated, skipped).
    """
    now = datetime.now(timezone.utc)
    payload = _posts_payload()

    added = updated = skipped = 0

    for item in payload:
        title = item["title"]
        slug = item["slug"]
        body_md = item["body"].strip()

        existing = Post.query.filter_by(slug=slug).first()

        if existing:
            if not refresh:
                skipped += 1
            else:
                existing.title = title
                existing.body_md = body_md
                existing.render_html()
                if existing.status != PostStatus.PUBLISHED:
                    existing.publish()
                existing.updated_at = now
                updated += 1
            continue

        p = Post(
            title=title,
            body_md=body_md,
            status=PostStatus.DRAFT,
            disable_quirks=False,
        )
        p.slug = slug  # deterministic; matches our list (incl. untitled fixed slugs)
        p.render_html()
        p.publish()
        db.session.add(p)
        added += 1

    db.session.commit()
    return added, updated, skipped


def clear_avocado_posts() -> int:
    """Delete ONLY the posts seeded by this module (by slug match). Returns deleted count."""
    slugs = {item["slug"] for item in _posts_payload()}
    to_delete = Post.query.filter(Post.slug.in_(slugs)).all()
    count = len(to_delete)
    for p in to_delete:
        db.session.delete(p)
    db.session.commit()
    return count


# -------------------------- Click command wrappers ---------------------------

@click.command("seed-avocados")
@click.option("--refresh/--no-refresh", default=False,
              help="Update existing posts with the same slug instead of skipping.")
@with_appcontext
def seed_avocados_command(refresh: bool):
    added, updated, skipped = upsert_avocado_posts(refresh=refresh)
    click.echo(f"Avocado seeding complete → added: {added}, updated: {updated}, skipped: {skipped}")


@click.command("seed-avocados-clear")
@with_appcontext
def seed_avocados_clear_command():
    n = clear_avocado_posts()
    click.echo(f"Removed {n} avocado post(s).")
