import json, html
d = json.load(open('data/projects.json', encoding='utf-8'))
P = {p['id']: p for p in d['projects']}

A = [
 dict(id='conception', img='assets/images/activites/conception-coupe.png', ex=['swatch-group-bienne','memorial-alsace-moselle'],
  fr=("Conception des structures", [
   "Une bonne structure se décide tôt. Aux côtés de l'architecte, nous cherchons le système porteur le plus juste : celui qui sert le projet, met la bonne matière au bon endroit et reste simple à construire.",
   "Membranes et coussins ETFE, charpentes bois et métal, façades complexes, matériaux biosourcés et géosourcés : nous concevons des ouvrages neufs comme des surélévations et des réhabilitations."]),
  en=("Structural design", [
   "A good structure is decided early. Alongside the architect, we look for the most fitting load-bearing system: one that serves the project, puts the right material in the right place and stays simple to build.",
   "Membranes and ETFE cushions, timber and steel frames, complex facades, bio- and geo-sourced materials: we design new buildings as well as vertical extensions and refurbishments."])),
 dict(id='calcul', img='assets/images/r2-cfd/01.jpg', ex=['villejuif','g1-rigidite'],
  fr=("Calcul et dimensionnement", [
   "Nous calculons et dimensionnons les structures et leurs assemblages selon les Eurocodes, avec leurs annexes nationales françaises et allemandes.",
   "Pour les ouvrages qui sortent des cas courants, nous travaillons aux éléments finis : membranes précontraintes, coussins sous pression, assemblages complexes, analyses dynamiques. Le calcul reste un outil : il doit rendre la structure plus simple, pas plus compliquée."]),
  en=("Analysis and sizing", [
   "We analyse and size structures and their connections to the Eurocodes, with their French and German national annexes.",
   "For structures beyond the usual cases, we use finite element analysis: prestressed membranes, pressurised cushions, complex connections, dynamic analyses. Calculation remains a tool: it should make the structure simpler, not more complicated."])),
 dict(id='expertise', img='assets/images/activites/expertise-sony-center.jpg', ex=['fachhochschule-rosenheim','gymnase-grassau'],
  fr=("Expertises et diagnostics", [
   "Fissures, déformations, changement d'usage, projet de surélévation : avant de transformer un bâtiment, il faut comprendre comment il tient. Nous analysons les structures existantes, en bois, en métal ou en béton, sur site et par le calcul.",
   "Nous en tirons un diagnostic clair, des solutions de renfort adaptées et un plan d'action hiérarchisé, jusqu'au suivi des travaux si besoin."]),
  en=("Surveys and assessments", [
   "Cracks, deformations, a change of use, a planned vertical extension: before transforming a building, you need to understand how it stands. We assess existing timber, steel and concrete structures, on site and by calculation.",
   "The result is a clear diagnosis, suitable strengthening solutions and a prioritised action plan, through to site supervision if needed."])),
 dict(id='modelisation', img='assets/images/ilot-condorcet/02.jpg', ex=['ilot-condorcet','gare-de-rennes'],
  fr=("Modélisation 3D et BIM", [
   "Nous modélisons nos projets en 3D : en paramétrique quand la géométrie l'exige (Rhino, Grasshopper), en BIM quand le projet le demande. Pour le bois, nous dessinons jusqu'aux pièces de fabrication avec Cadwork.",
   "Une maquette unique, partagée avec l'architecte et les entreprises, limite les erreurs entre conception, calcul et fabrication."]),
  en=("3D modelling and BIM", [
   "We model our projects in 3D: parametrically when the geometry calls for it (Rhino, Grasshopper), in BIM when the project requires it. For timber, we draw down to the fabrication parts with Cadwork.",
   "A single model, shared with the architect and the contractors, limits errors between design, analysis and fabrication."])),
 dict(id='programmation', img='assets/images/activites/programmation-grasshopper.png', ex=[],
  fr=("Programmation et optimisation", [
   "Quand les outils du marché ne suffisent pas, nous écrivons les nôtres. Avec Grasshopper et Rhino.Inside, nous relions directement la géométrie, le calcul et la fabrication, et nous développons des plugins pour RFEM, Cadwork et d'autres logiciels.",
   "Ce computational design nous permet d'explorer rapidement de nombreuses variantes, d'optimiser formes et sections, et d'automatiser les tâches répétitives pour consacrer plus de temps à la conception."]),
  en=("Programming and optimisation", [
   "When off-the-shelf tools are not enough, we write our own. With Grasshopper and Rhino.Inside, we link geometry, analysis and fabrication directly, and we develop plugins for RFEM, Cadwork and other software.",
   "This computational design lets us quickly explore many variants, optimise shapes and sections, and automate repetitive tasks so that more time goes into design."])),
 dict(id='robotique', img='assets/images/activites/robotique-emprinte.jpg', ex=[],
  fr=("Robotique et fabrication", [
   "Avec notre partenaire Dédalis, nous travaillons sur l'impression 3D béton et l'architecture robotique : des procédés qui mettent la matière seulement là où elle travaille et ouvrent la voie à des formes impossibles à coffrer.",
   "Nous y apportons notre regard d'ingénieur structure : une conception adaptée au procédé, la justification des éléments imprimés, et le passage du prototype à l'ouvrage."]),
  en=("Robotics and fabrication", [
   "With our partner Dédalis, we work on 3D concrete printing and robotic architecture: processes that place material only where it works and open the way to shapes that could never be formworked.",
   "We bring a structural engineer's perspective: design adapted to the process, verification of printed elements, and the step from prototype to building."])),
 dict(id='recherche', img='assets/images/activites/recherche-article.png', ex=['cargo-schwehhr','g1-analyse-modale'], links=[('Automation in Construction, 2020','https://doi.org/10.1016/j.autcon.2020.103184'),('Cement and Concrete Research, 2022','https://doi.org/10.1016/j.cemconres.2022.106741')],
  fr=("Recherche et développement", [
   "Une part de notre temps va à des projets de recherche et développement. Ils nous permettent d'appliquer nos méthodes à d'autres domaines et d'en revenir avec de nouvelles idées.",
   "Avec Leicht-bikes, nous mettons notre savoir-faire au service de la conception de vélos : calcul aux éléments finis de cadres en carbone, analyse modale, développement d'un vélo cargo pensé pour la ville.",
   "Nos travaux sur l'impression 3D béton s'appuient sur une thèse soutenue à l'École des Ponts ParisTech et ont fait l'objet de plusieurs publications scientifiques."]),
  en=("Research and development", [
   "Part of our time goes into research and development projects. They let us apply our methods to other fields and come back with new ideas.",
   "With Leicht-bikes, we put our know-how into bike design: finite element analysis of carbon frames, modal analysis, and the development of a cargo bike designed for the city.",
   "Our work on 3D concrete printing builds on a PhD completed at École des Ponts ParisTech and has led to several scientific publications."])),
]
INTRO = {
 'fr': ("Activités", "De la première esquisse aux plans de fabrication, nous intervenons à chaque étape de la vie d'un ouvrage : en assistance à maîtrise d'ouvrage, en maîtrise d'œuvre, en études d'exécution ou en expertise. Nous travaillons pour des architectes, des maîtres d'ouvrage et des entreprises, en France comme en Allemagne.", "Exemples", "Voir nos projets", "Un projet ? Parlons-en."),
 'en': ("Services", "From the first sketch to the fabrication drawings, we work at every stage of a building's life: as client's advisor, as design engineer, on detailed design or on surveys. Our clients are architects, building owners and contractors, in France as in Germany.", "Examples", "See our projects", "A project in mind? Let's talk."),
}
e = html.escape
# Titres des vignettes : majuscule à chaque mot, sauf les petits mots
# (et, des, de, du, and…), à la demande de Paul (déc. 2026).
SMALL = {'et', 'des', 'de', 'du', 'la', 'le', 'les', 'and', 'of', 'the'}
def card_title(t):
    return ' '.join(w if (i and w.lower() in SMALL) else w[:1].upper() + w[1:]
                    for i, w in enumerate(t.split(' ')))
def block(lang):
    t, lead, exl, allp, cta = INTRO[lang]
    o = [f'        <div class="lang-block lang-{lang}"' + (' style="display: none;"' if lang=='en' else '') + '>',
         '            <div class="page-header">', f'                <h1>{t}</h1>', '            </div>',
         '            <div class="services-intro">', f'                <p>{e(lead)}</p>', '            </div>',
         '            <nav class="services-cards">']
    for a in A:
        title = a[lang][0]
        if a.get('paper'):
            vis = ('<span class="service-card-img service-card-img--paper" aria-hidden="true">'
                   '<span class="paper-journal">Automation in Construction · 2020</span>'
                   '<span class="paper-title">Additive manufacturing of cantilever — From masonry to concrete 3D printing</span>'
                   '<span class="paper-authors">P. Carneau, R. Mesnil, N. Roussel, O. Baverel</span></span>')
        elif a['img']:
            vis = f'<span class="service-card-img"><img src="../{a["img"]}" alt="" loading="lazy" data-credit-src="{a["img"]}"></span>'
        else:
            vis = f'<span class="service-card-img service-card-img--glyph" aria-hidden="true">{e(a["glyph"])}</span>'
        o.append(f'                <a class="service-card" href="#{a["id"]}">{vis}<span class="service-card-title">{e(card_title(title))}</span></a>')
    o.append('            </nav>')
    o.append('            <div class="services-details">')
    for i, a in enumerate(A, 1):
        title, paras = a[lang]
        o.append(f'                <section class="service-detail" id="{a["id"] if lang=="fr" else a["id"]+"-en"}">')
        o.append(f'                    <div class="service-detail-num">{i:02d}</div>')
        o.append('                    <div class="service-detail-body">')
        o.append(f'                        <h2>{e(title)}</h2>')
        for p in paras: o.append(f'                        <p>{e(p)}</p>')
        if a['ex'] or a.get('links'):
            links = ' '.join(f'<a class="link-chip" href="../projets/projet.html?id={x}">{e(P[x]["title_en"] if lang=="en" and P[x].get("title_en") else P[x]["title"])}</a>' for x in a['ex'])
            links += ''.join(f' <a class="link-chip" href="{u}" target="_blank" rel="noopener">{e(t)}</a>' for t, u in a.get('links', []))
            o.append(f'                        <p class="service-examples"><span>{exl}</span> {links}</p>')
        o.append('                    </div>')
        o.append('                </section>')
    o.append('            </div>')
    o.append(f'            <div class="services-cta"><a class="link-chip" href="projets.html">{allp}</a> <a class="link-chip" href="contact.html">{cta}</a></div>')
    o.append('        </div>')
    return '\n'.join(o)

head = open('pages/projets.html', encoding='utf-8').read().split('<body')[0]
head = (head.replace('Nos projets - LEF-T', 'Nos activités - LEF-T')
        .replace('pages/projets.html', 'pages/activites.html'))
desc = "Conception et calcul des structures, expertises et diagnostics, modélisation 3D, computational design, robotique et R&amp;D : les activités de LEF-T, bureau d'études structure et façade."
import re
head = re.sub(r'(name="description" content=")[^"]*', r'\g<1>'+desc, head)
head = re.sub(r'(property="og:description" content=")[^"]*', r'\g<1>'+desc, head)
head = re.sub(r'(name="twitter:description" content=")[^"]*', r'\g<1>'+desc, head)
page = head + '''<body class="page-activites">
    <div id="header"></div>

    <main>
        <!-- BLOC FRANÇAIS -->
''' + block('fr') + '''

        <!-- BLOC ANGLAIS -->
''' + block('en') + '''
    </main>

    <div id="footer"></div>

    <script src="../includes/load-includes.js"></script>
    <script src="../js/credits.js"></script>
    <script src="../script.js"></script>
    <script>
        // Crédits « © Auteur » sur les vignettes (voir js/credits.js).
        // Les ancres FR et EN diffèrent (#calcul / #calcul-en) : on redirige
        // les liens des vignettes anglaises vers leurs sections.
        document.querySelectorAll('.lang-en .service-card').forEach(function (a) {
            a.setAttribute('href', a.getAttribute('href') + '-en');
        });
        loadCredits().then(function () {
            document.querySelectorAll('img[data-credit-src]').forEach(function (img) {
                var el = createCreditElement(img.getAttribute('data-credit-src'));
                if (el) img.parentNode.appendChild(el);
            });
        });
    </script>
</body>
</html>
'''
open('pages/activites.html', 'w', encoding='utf-8').write(page)
print('ok', len(page))
