"""Build SciLib Ontology 1.0.1: a physics domain module beside math.

The module follows the Mathlib pattern in ``interpretation/math``:

* one OWL class per Physlib directory;
* ``rdfs:subClassOf`` follows the directory parent;
* English and Russian labels and comments use academic section names;
* ``suggestedParentConcept*`` records the academic parent when it is not the folder parent;
* BFO is a reading of what the domain studies, not a superclass.

The Physlib dependency graph is not loaded here. That graph is a property graph
of Lean declarations. This file is only the TBox taxonomy.
"""
from __future__ import annotations

import shutil
from pathlib import Path

from rdflib import Graph, Literal, URIRef
from rdflib.namespace import OWL, RDF, RDFS, XSD

ROOT = Path(__file__).resolve().parents[1]
PHYS_SRC = ROOT.parent / "physlib" / "Physlib"
OUT = ROOT / "v_1_0_1"
PHYS_NS = "https://scilib.ai/ontology/interpretation/phys#"
CREATOR = "ivsinyakov"
DATE = "2026-11-28T12:00:00Z"

BFO = {
    "process": (
        "This class is a field of inquiry, not a BFO process. It studies processes (BFO_0000015) of independent continuants and the qualities (BFO_0000019) those processes carry.",
        "Этот класс — область исследования, а не процесс BFO. Он изучает процессы (BFO_0000015) независимых континуантов и качества (BFO_0000019), которые эти процессы несут.",
    ),
    "material": (
        "This class is a field of inquiry, not a material entity. It studies material entities (BFO_0000040) together with their qualities and processes.",
        "Этот класс — область исследования, а не материальная сущность. Он изучает материальные сущности (BFO_0000040) вместе с их качествами и процессами.",
    ),
    "region": (
        "This class is a field of inquiry, not a region. It studies spatial regions (BFO_0000006), temporal regions (BFO_0000008) and the structure that relates them.",
        "Этот класс — область исследования, а не пространственная область. Он изучает пространственные области (BFO_0000006), временные области (BFO_0000008) и структуру, которая их связывает.",
    ),
    "quality": (
        "This class is a field of inquiry. It studies specifically dependent continuants, above all qualities (BFO_0000019), and the generically dependent continuants (BFO_0000031) used to record them.",
        "Этот класс — область исследования. Он изучает специфически зависимые континуанты, прежде всего качества (BFO_0000019), и родовито зависимые континуанты (BFO_0000031), которыми их записывают.",
    ),
    "quantum": (
        "This class is a field of inquiry, not a quantum system. It studies quantum processes and specifically dependent continuants such as states and observables.",
        "Этот класс — область исследования, а не квантовая система. Он изучает квантовые процессы и специфически зависимые континуанты: состояния и наблюдаемые.",
    ),
    "information": (
        "This class is a field of inquiry over generically dependent continuants (BFO_0000031): symbolic systems of dimensions and units, not the physical qualities they measure.",
        "Этот класс — область исследования родовито зависимых континуантов (BFO_0000031): символических систем размерностей и единиц, а не физических качеств, которые они измеряют.",
    ),
    "math": (
        "Supporting formal mathematics shipped inside Physlib. The class is not a physical domain and is not a subclass of Physics. It describes generically dependent continuants (formal structures), not material entities or processes.",
        "Вспомогательная формальная математика в составе Physlib. Класс не является физическим доменом и не является подклассом физики. Он описывает родовито зависимые континуанты (формальные структуры), а не материальные сущности или процессы.",
    ),
    "artifact": (
        "Library infrastructure: notes, linters and editorial markers. This is not a scientific domain and is not a subclass of Physics.",
        "Инфраструктура библиотеки: заметки, линтеры и редакционные пометки. Это не научный домен и не подкласс физики.",
    ),
}

# path, en, ru, gloss_en, gloss_ru, bfo or "", academic parent en or "", academic parent ru or ""
# Academic parent is filled in when it should not be the directory parent.
ROWS: list[tuple[str, str, str, str, str, str, str, str]] = []


def add(path, en, ru, gloss_en, gloss_ru, bfo="", sug_en="", sug_ru=""):
    ROWS.append((path, en, ru, gloss_en, gloss_ru, bfo, sug_en, sug_ru))


def load_rows():
    # Classical field theory
    add("ClassicalFieldTheory", "Classical field theory", "Классическая теория поля",
        "Classical field theory studies fields as quantities assigned over space and time, and the actions and gauge symmetries that govern them.",
        "Классическая теория поля изучает поля как величины, заданные на пространстве и времени, а также действия и калибровочные симметрии, которые ими управляют.",
        "process")
    add("ClassicalFieldTheory/GaugeTheory", "Gauge theory", "Калибровочная теория",
        "Gauge theory studies fields whose values are determined only up to a local symmetry, together with the connections that compare them.",
        "Калибровочная теория изучает поля, заданные лишь с точностью до локальной симметрии, и связности, которыми эти поля сравнивают.")
    add("ClassicalFieldTheory/GaugeTheory/LocalGaugeData", "Local gauge data", "Локальные калибровочные данные",
        "Local gauge data are the group-valued transformations and connection forms assigned on a region, from which the gauge field is reconstructed.",
        "Локальные калибровочные данные — это групповые преобразования и формы связности на области, по которым восстанавливается калибровочное поле.")
    add("ClassicalFieldTheory/Local", "Local field variations", "Локальные вариации поля",
        "Admissible local variations are compactly supported changes of a field used to derive the Euler-Lagrange equations.",
        "Допустимые локальные вариации — это изменения поля с компактным носителем, по которым выводят уравнения Эйлера-Лагранжа.")

    # Classical mechanics
    add("ClassicalMechanics", "Classical mechanics", "Классическая механика",
        "Classical mechanics studies the motion of material bodies under forces, from Newtonian systems to Lagrangian and Hamiltonian formulations.",
        "Классическая механика изучает движение материальных тел под действием сил: от ньютоновых систем до лагранжева и гамильтонова формализма.",
        "process")
    add("ClassicalMechanics/ConfigurationSpace", "Configuration space", "Конфигурационное пространство",
        "The configuration space is the manifold of possible positions of a mechanical system, before velocities or momenta are added.",
        "Конфигурационное пространство — это многообразие возможных положений механической системы, еще без скоростей и импульсов.")
    add("ClassicalMechanics/DampedHarmonicOscillator", "Damped harmonic oscillator", "Затухающий гармонический осциллятор",
        "The damped harmonic oscillator is a linear oscillator that loses energy to a velocity-dependent friction force.",
        "Затухающий гармонический осциллятор — это линейный осциллятор, теряющий энергию из-за силы трения, зависящей от скорости.")
    add("ClassicalMechanics/FreeParticle", "Free particle", "Свободная частица",
        "A free particle moves with no applied force, so its momentum is conserved and its trajectory is uniform and rectilinear.",
        "Свободная частица движется без приложенной силы: импульс сохраняется, а траектория прямолинейна и равномерна.")
    add("ClassicalMechanics/HamiltonianMechanics", "Hamiltonian mechanics", "Гамильтонова механика",
        "Hamiltonian mechanics formulates classical motion as Hamilton's equations on phase space, with energy as the Hamiltonian.",
        "Гамильтонова механика описывает классическое движение уравнениями Гамильтона на фазовом пространстве, где энергия задана гамильтонианом.")
    add("ClassicalMechanics/HarmonicOscillator", "Harmonic oscillator", "Гармонический осциллятор",
        "The classical harmonic oscillator is a system with a restoring force linear in displacement, and a conserved total energy.",
        "Классический гармонический осциллятор — это система с возвращающей силой, линейной по смещению, и с сохраняющейся полной энергией.")
    add("ClassicalMechanics/HarmonicOscillator/Geometric", "Geometry of the harmonic oscillator", "Геометрия гармонического осциллятора",
        "This section describes the configuration space of the harmonic oscillator and the geometric form of its trajectories.",
        "Раздел описывает конфигурационное пространство гармонического осциллятора и геометрический вид его траекторий.")
    add("ClassicalMechanics/HarmonicOscillator/Solution", "Amplitude-phase solution", "Решение в амплитуде и фазе",
        "The amplitude-phase parametrization writes the oscillator solution as a conserved amplitude and a uniformly advancing phase.",
        "Амплитудно-фазовая параметризация записывает решение осциллятора как сохраняющуюся амплитуду и равномерно растущую фазу.")
    add("ClassicalMechanics/Lagrangian", "Lagrangian mechanics", "Лагранжева механика",
        "Lagrangian mechanics derives equations of motion from a Lagrangian on the tangent bundle of configuration space.",
        "Лагранжева механика выводит уравнения движения из лагранжиана на касательном расслоении конфигурационного пространства.")
    add("ClassicalMechanics/Mass", "Mass", "Масса",
        "Mass is the inertial quality of a body. This section fixes its dimension and the unit in which that quality is reported.",
        "Масса — инертное качество тела. Раздел фиксирует ее размерность и единицу, в которой это качество записывают.",
        "quality")
    add("ClassicalMechanics/OrbitalMechanics", "Orbital mechanics", "Небесная механика орбит",
        "Orbital mechanics studies trajectories in an inverse-square gravitational field, including the vis-viva relation for circular orbits.",
        "Небесная механика орбит изучает траектории в гравитационном поле с законом обратных квадратов, включая соотношение vis-viva для круговых орбит.")
    add("ClassicalMechanics/Pendulum", "Pendulum", "Маятник",
        "Pendulum dynamics studies bodies constrained to swing under gravity, including the coplanar double pendulum.",
        "Динамика маятника изучает тела, качающиеся в поле тяжести при связи, включая плоский двойной маятник.")
    add("ClassicalMechanics/Pendulum/SimplePendulum", "Simple pendulum", "Математический маятник",
        "The simple gravity pendulum is a point mass on a massless rod, moving on a circle under uniform gravity.",
        "Математический маятник — это точечная масса на невесомом стержне, движущаяся по окружности в однородном поле тяжести.")
    add("ClassicalMechanics/Pendulum/SimplePendulum/Geometric", "Geometry of the simple pendulum", "Геометрия математического маятника",
        "This section describes the configuration space of the simple pendulum, a circle parametrized by the swing angle.",
        "Раздел описывает конфигурационное пространство математического маятника: окружность, параметризованную углом отклонения.")
    add("ClassicalMechanics/PointParticle", "Point particle", "Материальная точка",
        "A point particle is an idealized body whose whole mass is located at one position in space.",
        "Материальная точка — это идеализированное тело, вся масса которого сосредоточена в одном положении в пространстве.")
    add("ClassicalMechanics/PointParticle/NewtonianSystem", "Newtonian point-particle system", "Ньютонова система материальных точек",
        "A Newtonian system is a finite set of point particles whose accelerations are fixed by Newton's second law.",
        "Ньютонова система — это конечный набор материальных точек, ускорения которых заданы вторым законом Ньютона.")
    add("ClassicalMechanics/RigidBody", "Rigid body dynamics", "Динамика твердого тела",
        "Rigid body dynamics studies extended bodies whose mutual distances are fixed, including angular momentum about a point.",
        "Динамика твердого тела изучает протяженные тела с неизменными взаимными расстояниями, включая момент импульса относительно точки.")
    add("ClassicalMechanics/Scattering", "Classical scattering", "Классическое рассеяние",
        "Classical scattering studies the deflection of a trajectory by a potential, including scattering on a perfectly rigid sphere.",
        "Классическое рассеяние изучает отклонение траектории потенциалом, включая рассеяние на абсолютно твердой сфере.")
    add("ClassicalMechanics/Vibrations", "Small oscillations", "Малые колебания",
        "Small oscillations linearize coupled motion near equilibrium. The Physlib case is the symmetric linear triatomic molecule.",
        "Малые колебания линеаризуют связанное движение вблизи равновесия. В Physlib разобрана симметричная линейная трехатомная молекула.")
    add("ClassicalMechanics/WaveEquation", "Wave equation", "Волновое уравнение",
        "The wave equation is the linear partial differential equation for disturbances that propagate at finite speed.",
        "Волновое уравнение — это линейное уравнение в частных производных для возмущений, распространяющихся с конечной скоростью.",
        "", "Wave physics", "Физика волн")

    # Condensed matter
    add("CondensedMatter", "Condensed matter physics", "Физика конденсированного состояния",
        "Condensed matter physics studies the collective qualities and processes of many-particle matter: crystals, bands, response and topology.",
        "Физика конденсированного состояния изучает коллективные качества и процессы многочастичного вещества: кристаллы, зоны, отклик и топологию.",
        "material")
    add("CondensedMatter/BandTheory", "Electronic band theory", "Зонная теория",
        "Band theory explains the allowed energies of electrons in a periodic crystal and the distinction between metals and insulators.",
        "Зонная теория объясняет разрешенные энергии электронов в периодическом кристалле и различие металлов и диэлектриков.")
    add("CondensedMatter/Crystal", "Crystal structure", "Кристаллическая структура",
        "Crystal structure describes a solid as a lattice of cells and sites, before electronic bands are assigned to those sites.",
        "Кристаллическая структура описывает твердое тело как решетку ячеек и узлов, еще до того, как этим узлам сопоставлены электронные зоны.")
    add("CondensedMatter/Crystal/Bravais", "Bravais lattices", "Решетки Браве",
        "A Bravais lattice is the discrete translation symmetry of a crystal, classified by the geometry of its primitive cell.",
        "Решетка Браве — это дискретная трансляционная симметрия кристалла, классифицируемая геометрией примитивной ячейки.")
    add("CondensedMatter/Crystal/Symmetry", "Crystal symmetry", "Симметрия кристалла",
        "Crystal symmetry collects the point-group and space-group operations that leave a crystal structure unchanged.",
        "Симметрия кристалла собирает операции точечной и пространственной группы, оставляющие структуру кристалла неизменной.")
    add("CondensedMatter/LatticeModels", "Lattice models", "Решеточные модели",
        "Lattice models replace a continuous solid by degrees of freedom on a discrete lattice, as in the Hubbard and Ising settings.",
        "Решеточные модели заменяют непрерывное твердое тело степенями свободы на дискретной решетке, как в моделях Хаббарда и Изинга.")
    add("CondensedMatter/ManyBody", "Many-body physics", "Многочастичная физика",
        "Many-body physics studies interacting collections of particles whose collective states are not products of one-particle states.",
        "Многочастичная физика изучает взаимодействующие наборы частиц, коллективные состояния которых не являются произведениями одночастичных.")
    add("CondensedMatter/Response", "Linear response theory", "Теория линейного отклика",
        "Linear response relates a small applied disturbance to the induced change in a measurable quality of a material.",
        "Теория линейного отклика связывает малое внешнее возмущение с вызванным изменением измеримого качества материала.")
    add("CondensedMatter/Thermoelectric", "Thermoelectric transport", "Термоэлектрический перенос",
        "Thermoelectric transport studies charge and heat currents driven together, including the thermoelectric figure of merit.",
        "Термоэлектрический перенос изучает совместно текущие токи заряда и тепла, включая термоэлектрическую добротность.")
    add("CondensedMatter/TightBindingChain", "Tight-binding chain", "Цепочка сильной связи",
        "The tight-binding chain is a one-dimensional lattice whose electrons hop between neighbouring sites.",
        "Цепочка сильной связи — это одномерная решетка, электроны которой перескакивают между соседними узлами.")
    add("CondensedMatter/Topology", "Topological condensed matter", "Топологические фазы конденсированного состояния",
        "Topological condensed matter classifies gapped phases by global invariants that are stable under continuous deformations.",
        "Топологическое конденсированное состояние классифицирует щелевые фазы глобальными инвариантами, устойчивыми к непрерывным деформациям.")

    # Cosmology
    add("Cosmology", "Cosmology", "Космология",
        "Cosmology studies the large-scale structure and evolution of the universe as a physical system.",
        "Космология изучает крупномасштабную структуру и эволюцию Вселенной как физической системы.",
        "process")
    add("Cosmology/FLRW", "FLRW cosmology", "Космология Фридмана-Леметра-Робертсона-Уокера",
        "FLRW cosmology is the homogeneous and isotropic expanding universe, including the relation between expansion and the age of the universe.",
        "Космология FLRW — это однородная и изотропная расширяющаяся Вселенная, включая связь расширения с возрастом Вселенной.")
    add("Cosmology/FLRW/SpecificCases", "Exact FLRW solutions", "Точные решения FLRW",
        "Exact FLRW solutions include the Einstein-de Sitter universe, a flat matter-dominated cosmology.",
        "Точные решения FLRW включают вселенную Эйнштейна-де Ситтера: плоскую космологию с доминированием вещества.")

    # Electromagnetism
    add("Electromagnetism", "Electromagnetism", "Электродинамика",
        "Electromagnetism studies electric and magnetic fields, their sources, and the forces they exert on charges and currents.",
        "Электродинамика изучает электрические и магнитные поля, их источники и силы, с которыми они действуют на заряды и токи.",
        "process")
    add("Electromagnetism/Charge", "Electric charge", "Электрический заряд",
        "Electric charge is the quality that sources the electromagnetic field. This section fixes its dimension and unit.",
        "Электрический заряд — качество, которое служит источником электромагнитного поля. Раздел фиксирует его размерность и единицу.",
        "quality")
    add("Electromagnetism/Current", "Electric current", "Электрический ток",
        "Electric current is the flow of charge. The Physlib development includes the magnetostatics of a circular coil.",
        "Электрический ток — это течение заряда. В Physlib разобрана магнитостатика кругового витка.")
    add("Electromagnetism/Distributional", "Distributional electromagnetic potentials", "Электромагнитные потенциалы в распределениях",
        "Distributional potentials represent electromagnetic fields whose sources are concentrated, using generalized functions.",
        "Потенциалы в распределениях описывают электромагнитные поля с сосредоточенными источниками на языке обобщенных функций.")
    add("Electromagnetism/Dynamics", "Electromagnetic dynamics", "Динамика электромагнитного поля",
        "Electromagnetic dynamics studies how fields evolve, beginning with the source-free theory in free space.",
        "Динамика электромагнитного поля изучает эволюцию полей, начиная с теории без источников в свободном пространстве.")
    add("Electromagnetism/Kinematics", "Electromagnetic kinematics", "Кинематика электромагнитного поля",
        "Electromagnetic kinematics describes how electric and magnetic fields transform, including boosts between inertial frames.",
        "Кинематика электромагнитного поля описывает преобразование электрического и магнитного полей, включая бусты между инерциальными системами.")
    add("Electromagnetism/PointParticle", "Electromagnetic point particle", "Точечный заряд",
        "This section studies the field of a stationary point charge, starting from the one-dimensional electrostatic problem.",
        "Раздел изучает поле неподвижного точечного заряда, начиная с одномерной электростатики.")
    add("Electromagnetism/TemperedDistributional", "Tempered distributional electromagnetism", "Электродинамика в умеренных распределениях",
        "Tempered distributions restrict distributional electromagnetic potentials to the Schwartz setting used in Fourier analysis.",
        "Умеренные распределения ограничивают электромагнитные потенциалы классом Шварца, нужным для анализа Фурье.")
    add("Electromagnetism/TemperedDistributional/Dynamics", "Tempered distributional dynamics", "Динамика в умеренных распределениях",
        "This section formulates the dynamics of the Lorentz current density in the tempered-distribution setting.",
        "Раздел формулирует динамику лоренцевой плотности тока в классе умеренных распределений.")
    add("Electromagnetism/ThreeDimension", "Three-dimensional electromagnetism", "Трехмерная электродинамика",
        "Three-dimensional electromagnetism specializes the field theory to ordinary physical space of dimension three.",
        "Трехмерная электродинамика переносит теорию поля в обычное физическое пространство размерности три.")
    add("Electromagnetism/Vacuum", "Electromagnetic vacuum", "Электромагнитный вакуум",
        "The electromagnetic vacuum here is free space carrying uniform electric and magnetic fields, with no charges or currents.",
        "Электромагнитный вакуум здесь — свободное пространство с однородными электрическим и магнитным полями, без зарядов и токов.")

    # Fluid dynamics
    add("FluidDynamics", "Fluid dynamics", "Гидродинамика",
        "Fluid dynamics studies the motion of continuous media: velocity fields, flows and the balance laws that govern them.",
        "Гидродинамика изучает движение сплошных сред: поля скорости, течения и законы сохранения, которые ими управляют.",
        "process", "Continuum mechanics", "Механика сплошных сред")
    add("FluidDynamics/CauchyFlow", "Cauchy flow", "Течение Коши",
        "A Cauchy flow is a continuum motion presented through the deformation of material elements and the associated balance laws.",
        "Течение Коши — это движение сплошной среды, заданное деформацией материальных элементов и соответствующими законами баланса.")
    add("FluidDynamics/Euler", "Euler equations", "Уравнения Эйлера",
        "The Euler equations govern an inviscid fluid, expressing momentum balance without viscous stress.",
        "Уравнения Эйлера описывают невязкую жидкость: баланс импульса без вязких напряжений.")
    add("FluidDynamics/FluidFlow", "Fluid flow", "Течение жидкости",
        "A fluid flow is a time-dependent velocity field on a region of space, the basic kinematic object of fluid dynamics.",
        "Течение жидкости — это зависящее от времени поле скорости на области пространства, основной кинематический объект гидродинамики.")
    add("FluidDynamics/ThermodynamicCauchyFlow", "Thermodynamic Cauchy flow", "Термодинамическое течение Коши",
        "A thermodynamic Cauchy flow adds temperature and internal energy to a continuum motion, so that mechanics and heat are carried together.",
        "Термодинамическое течение Коши добавляет к движению сплошной среды температуру и внутреннюю энергию, так что механика и тепло ведутся совместно.")

    add("LatticeQFT", "Lattice quantum field theory", "Решеточная квантовая теория поля",
        "Lattice quantum field theory replaces continuous spacetime by a discrete lattice so that a quantum field theory can be defined and computed non-perturbatively.",
        "Решеточная квантовая теория поля заменяет непрерывное пространство-время дискретной решеткой, чтобы квантовую теорию поля можно было задать и считать непертурбативно.",
        "quantum", "Quantum field theory", "Квантовая теория поля")

    # Mathematics support — not under Physics
    add("Mathematics", "Mathematics (Physlib support library)", "Математика (служебная библиотека Physlib)",
        "This is the formal mathematics that Physlib develops for its own proofs. It is a mathematical domain, not a branch of physics.",
        "Это формальная математика, которую Physlib развивает для собственных доказательств. Это математический домен, а не раздел физики.",
        "math", "Mathematics", "Математика")
    add("Mathematics/Calculus", "Calculus on normed spaces", "Анализ на нормированных пространствах",
        "This section collects differential calculus used by physics proofs, including the adjoint of a Frechet derivative.",
        "Раздел собирает дифференциальное исчисление для физических доказательств, включая сопряженную производную Фреше.")
    add("Mathematics/Calculus/Wirtinger", "Wirtinger calculus", "Исчисление Виртингера",
        "Wirtinger calculus differentiates real functions of complex variables by treating a variable and its conjugate as independent.",
        "Исчисление Виртингера дифференцирует вещественные функции комплексных переменных, считая переменную и ее сопряжение независимыми.")
    add("Mathematics/Distribution", "Schwartz distributions", "Распределения Шварца",
        "Schwartz distributions extend functions so that concentrated sources and polynomial weights, such as multiplication by the coordinate, are defined.",
        "Распределения Шварца расширяют функции так, чтобы были определены сосредоточенные источники и полиномиальные веса, например умножение на координату.")
    add("Mathematics/ForMathlib", "Results intended for Mathlib", "Результаты для переноса в Mathlib",
        "These lemmas are mathematics proved inside Physlib with the intention that they belong in Mathlib rather than in a physics section.",
        "Эти леммы доказаны внутри Physlib как математика, которой место в Mathlib, а не в физическом разделе.")
    add("Mathematics/ForMathlib/DataStructures", "Auxiliary data structures", "Вспомогательные структуры данных",
        "Auxiliary data structures collect algebraic containers, such as matrices, used by lemmas not yet upstreamed to Mathlib.",
        "Вспомогательные структуры данных собирают алгебраические контейнеры, например матрицы, для лемм, еще не перенесенных в Mathlib.")
    add("Mathematics/ForMathlib/DataStructures/Matrix", "Matrix identities", "Матричные тождества",
        "Matrix identities proved for later Mathlib use, including Lie's trace formula.",
        "Матричные тождества, доказанные для последующего переноса в Mathlib, включая формулу следа Ли.")
    add("Mathematics/ForMathlib/Fin", "Finite ordinals", "Конечные ординалы Fin",
        "Lemmas about the type Fin of bounded natural numbers, including involutions of a finite index set.",
        "Леммы о типе Fin ограниченных натуральных чисел, включая инволюции конечного множества индексов.")
    add("Mathematics/ForMathlib/Integration", "Integration lemmas", "Леммы об интегрировании",
        "Basic integration results proved in Physlib ahead of the corresponding Mathlib API.",
        "Базовые результаты об интегрировании, доказанные в Physlib раньше соответствующего интерфейса Mathlib.")
    add("Mathematics/ForMathlib/List", "List lemmas", "Леммы о списках",
        "Lemmas about lists, including insertion at an index, kept here until they can move to Mathlib.",
        "Леммы о списках, включая вставку по индексу; они лежат здесь, пока их можно перенести в Mathlib.")
    add("Mathematics/ForMathlib/OneParameterSubgroups", "One-parameter subgroups", "Однопараметрические подгруппы",
        "One-parameter subgroups of real Banach algebras are the continuous homomorphisms from the additive reals used in Lie theory.",
        "Однопараметрические подгруппы вещественных банаховых алгебр — это непрерывные гомоморфизмы из аддитивной прямой, нужные теории Ли.")
    add("Mathematics/ForMathlib/Trigonometry", "Trigonometric inequalities", "Тригонометрические неравенства",
        "Strict bounds on trigonometric functions, including the square of the sine, used by physical estimates.",
        "Строгие оценки тригонометрических функций, включая квадрат синуса, нужные для физических оценок.")
    add("Mathematics/Groups", "Matrix groups", "Матричные группы",
        "Matrix groups used throughout physics, developed here as mathematics: rotations and special unitary groups.",
        "Матричные группы, нужные в физике, развиты здесь как математика: вращения и специальные унитарные группы.")
    add("Mathematics/Groups/SO3", "Rotation group SO(3)", "Группа вращений SO(3)",
        "SO(3) is the group of orientation-preserving rotations of three-dimensional Euclidean space.",
        "SO(3) — группа сохраняющих ориентацию вращений трехмерного евклидова пространства.")
    add("Mathematics/Groups/SpecialUnitary", "Special unitary group", "Специальная унитарная группа",
        "The special unitary group SU(n) is the group of unitary n by n matrices of determinant one.",
        "Специальная унитарная группа SU(n) — это группа унитарных матриц размера n на n с определителем один.")
    add("Mathematics/Groups/SpecialUnitary/LieAlgebra", "Lie algebra of SU(n)", "Алгебра Ли группы SU(n)",
        "The Lie algebra of SU(n) consists of traceless skew-Hermitian matrices, with the adjoint representation of the group.",
        "Алгебра Ли группы SU(n) состоит из бесследовых косоэрмитовых матриц; здесь же задано присоединенное представление группы.")
    add("Mathematics/Groups/SpecialUnitary/LieAlgebra/GellMann", "Gell-Mann basis", "Базис Гелл-Манна",
        "The Gell-Mann basis is the standard basis of the Lie algebra of SU(3), used for the adjoint action.",
        "Базис Гелл-Манна — стандартный базис алгебры Ли группы SU(3), в котором записано присоединенное действие.")
    add("Mathematics/InnerProductSpace", "Inner product spaces", "Пространства со скалярным произведением",
        "Inner product spaces and adjoints of linear maps are the functional-analytic setting of quantum observables.",
        "Пространства со скалярным произведением и сопряженные линейные отображения — функционально-аналитическая среда квантовых наблюдаемых.")
    add("Mathematics/KroneckerDelta", "Kronecker delta", "Символ Кронекера",
        "The Kronecker delta is the discrete identity tensor, equal to one on equal indices and zero otherwise.",
        "Символ Кронекера — дискретный единичный тензор: единица при совпадающих индексах и нуль иначе.")
    add("Mathematics/LeviCivita", "Levi-Civita symbol", "Символ Леви-Чивиты",
        "The Levi-Civita symbol is the totally antisymmetric tensor used for orientations, cross products and determinants.",
        "Символ Леви-Чивиты — полностью антисимметричный тензор для ориентаций, векторных произведений и определителей.")
    add("Mathematics/Modules", "Modules and conjugate modules", "Модули и сопряженные модули",
        "Module theory used by Physlib, including the conjugate module that reverses the scalar action of a complex structure.",
        "Теория модулей в Physlib, включая сопряженный модуль, который обращает скалярное действие комплексной структуры.")
    add("Mathematics/SpecialFunctions", "Special functions", "Специальные функции",
        "Special functions arising in exact physical solutions, including the complete elliptic integral of the first kind.",
        "Специальные функции точных физических решений, включая полный эллиптический интеграл первого рода.")
    add("Mathematics/VariationalCalculus", "Calculus of variations", "Вариационное исчисление",
        "The calculus of variations studies functionals of fields and paths. Physlib records the fundamental lemma used to pass from a vanishing integral to a vanishing integrand.",
        "Вариационное исчисление изучает функционалы полей и путей. В Physlib записана основная лемма, по которой из нулевого интеграла следует нулевая подынтегральная функция.")

    # Meta — not under Physics
    add("Meta", "Library infrastructure", "Инфраструктура библиотеки",
        "Editorial and tooling code for Physlib: file inventories, informal notes, linter exemptions, remarks and TODO markers. Not a physics domain.",
        "Служебный код Physlib: перечень файлов, неформальные заметки, исключения линтера, замечания и маркеры TODO. Это не физический домен.",
        "artifact", "Library infrastructure", "Инфраструктура библиотеки")
    add("Meta/Informal", "Informal statements", "Неформальные утверждения",
        "Informal definitions and lemmas record a claim in natural language before it has a kernel-checked proof.",
        "Неформальные определения и леммы фиксируют утверждение на естественном языке до доказательства, проверенного ядром.")
    add("Meta/Linters", "Linter exemptions", "Исключения линтера",
        "Linter exemptions record Physlib declarations that intentionally break a stylistic rule, such as underscores in definition names.",
        "Исключения линтера фиксируют объявления Physlib, которые намеренно нарушают стилистическое правило, например подчеркивания в именах определений.")
    add("Meta/Notes", "Notes", "Заметки",
        "Notes are the underlying structure for editorial commentary attached to the library.",
        "Заметки — это базовая структура редакционного комментария, прикрепленного к библиотеке.")
    add("Meta/Remark", "Remarks", "Замечания",
        "Remarks are the underlying structure for short observations that are not theorems.",
        "Замечания — это базовая структура коротких наблюдений, которые не являются теоремами.")
    add("Meta/TODO", "TODO markers", "Маркеры TODO",
        "TODO markers are the underlying structure for recorded items of unfinished library work.",
        "Маркеры TODO — это базовая структура записанных пунктов незаконченной работы над библиотекой.")

    # Optics
    add("Optics", "Optics", "Оптика",
        "Optics studies the propagation and polarization of light as a classical wave or electromagnetic field.",
        "Оптика изучает распространение и поляризацию света как классической волны или электромагнитного поля.",
        "process")
    add("Optics/Polarization", "Polarization of light", "Поляризация света",
        "Polarization describes the orientation of the electric-field oscillation in a light wave.",
        "Поляризация описывает направление колебаний электрического поля в световой волне.")

    # Particles
    add("Particles", "Particle physics", "Физика элементарных частиц",
        "Particle physics studies elementary particles, their charges, and the gauge theories that classify them.",
        "Физика элементарных частиц изучает элементарные частицы, их заряды и калибровочные теории, которые их классифицируют.",
        "quantum")
    add("Particles/BeyondTheStandardModel", "Physics beyond the Standard Model", "Физика за пределами Стандартной модели",
        "Beyond-Standard-Model physics studies unified and extended gauge theories that contain the Standard Model as a limit.",
        "Физика за пределами Стандартной модели изучает объединенные и расширенные калибровочные теории, пределом которых является Стандартная модель.")
    add("Particles/BeyondTheStandardModel/GeorgiGlashow", "Georgi-Glashow SU(5) model", "Модель Джорджи-Глэшоу SU(5)",
        "The Georgi-Glashow model unifies the Standard Model gauge group inside SU(5).",
        "Модель Джорджи-Глэшоу вкладывает калибровочную группу Стандартной модели в SU(5).")
    add("Particles/BeyondTheStandardModel/PatiSalam", "Pati-Salam model", "Модель Пати-Салама",
        "The Pati-Salam model unifies quarks and leptons in a left-right gauge theory based on SU(4) times SU(2) times SU(2).",
        "Модель Пати-Салама объединяет кварки и лептоны в лево-правой калибровочной теории на группе SU(4) на SU(2) на SU(2).")
    add("Particles/BeyondTheStandardModel/RHN", "Right-handed neutrinos", "Правые нейтрино",
        "Right-handed neutrinos are singlets under the Standard Model gauge group, added to give neutrinos a mass.",
        "Правые нейтрино — синглеты калибровочной группы Стандартной модели, добавленные для того, чтобы нейтрино имело массу.")
    add("Particles/BeyondTheStandardModel/RHN/AnomalyCancellation", "Anomaly cancellation with right-handed neutrinos", "Сокращение аномалий с правыми нейтрино",
        "Anomaly cancellation conditions for the Standard Model extended by right-handed neutrinos.",
        "Условия сокращения аномалий для Стандартной модели, расширенной правыми нейтрино.")
    add("Particles/BeyondTheStandardModel/RHN/AnomalyCancellation/NoGrav", "Anomalies without gravity, with right-handed neutrinos", "Аномалии без гравитации, с правыми нейтрино",
        "The anomaly-cancellation system of the Standard Model with right-handed neutrinos, excluding the gravitational anomaly.",
        "Система сокращения аномалий Стандартной модели с правыми нейтрино без гравитационной аномалии.")
    add("Particles/BeyondTheStandardModel/RHN/AnomalyCancellation/Ordinary", "Ordinary anomaly system with right-handed neutrinos", "Обычная система аномалий с правыми нейтрино",
        "The ordinary anomaly-cancellation system of the Standard Model with right-handed neutrinos, without an extra hypercharge equation.",
        "Обычная система сокращения аномалий Стандартной модели с правыми нейтрино, без дополнительного уравнения на гиперзаряд.")
    add("Particles/BeyondTheStandardModel/RHN/AnomalyCancellation/PlusU1", "B minus L with right-handed neutrinos", "B минус L с правыми нейтрино",
        "The difference of baryon and lepton number as a U(1) symmetry of the Standard Model with right-handed neutrinos.",
        "Разность барионного и лептонного чисел как симметрия U(1) Стандартной модели с правыми нейтрино.")
    add("Particles/BeyondTheStandardModel/Spin10", "Spin(10) unification", "Объединение Spin(10)",
        "The Spin(10) model unifies one generation of Standard Model fermions in a single spinor representation.",
        "Модель Spin(10) объединяет одно поколение фермионов Стандартной модели в одном спинорном представлении.")
    add("Particles/BeyondTheStandardModel/TwoHDM", "Two-Higgs-doublet model", "Модель с двумя дублетами Хиггса",
        "The two-Higgs-doublet model extends the Standard Model by a second scalar doublet.",
        "Модель с двумя дублетами Хиггса расширяет Стандартную модель вторым скалярным дублетом.")
    add("Particles/FlavorPhysics", "Flavor physics", "Физика ароматов",
        "Flavor physics studies the mixing and transitions among quark and lepton generations.",
        "Физика ароматов изучает смешивание и переходы между поколениями кварков и лептонов.")
    add("Particles/FlavorPhysics/CKMMatrix", "CKM matrix", "Матрица Кабиббо-Кобаяши-Маскавы",
        "The CKM matrix is the unitary mixing matrix of quark flavor charged currents.",
        "Матрица CKM — унитарная матрица смешивания кварковых заряженных токов.")
    add("Particles/FlavorPhysics/CKMMatrix/StandardParameterization", "Standard CKM parameterization", "Стандартная параметризация CKM",
        "The standard parameterization writes the CKM matrix through three mixing angles and one CP-violating phase.",
        "Стандартная параметризация записывает матрицу CKM через три угла смешивания и одну фазу нарушения CP.")
    add("Particles/NeutrinoPhysics", "Neutrino physics", "Физика нейтрино",
        "Neutrino physics studies neutrino flavor mixing. Physlib formalizes the PMNS matrix.",
        "Физика нейтрино изучает смешивание ароматов нейтрино. В Physlib формализована матрица PMNS.")
    add("Particles/StandardModel", "Standard Model", "Стандартная модель",
        "The Standard Model is the gauge theory of strong and electroweak interactions, recorded here through its representations and fields.",
        "Стандартная модель — калибровочная теория сильного и электрослабого взаимодействий; здесь она записана через представления и поля.")
    add("Particles/StandardModel/AnomalyCancellation", "Standard Model anomaly cancellation", "Сокращение аномалий Стандартной модели",
        "Anomaly cancellation conditions constrain the hypercharges of an n-family Standard Model.",
        "Условия сокращения аномалий ограничивают гиперзаряды Стандартной модели с n поколениями.")
    add("Particles/StandardModel/AnomalyCancellation/NoGrav", "Standard Model anomalies without gravity", "Аномалии Стандартной модели без гравитации",
        "Anomaly cancellation in the Standard Model with the gravitational anomaly left out.",
        "Сокращение аномалий в Стандартной модели без гравитационной аномалии.")
    add("Particles/StandardModel/AnomalyCancellation/NoGrav/One", "One-family anomaly lemmas", "Леммы об аномалиях одного поколения",
        "Lemmas about the anomaly-cancellation equations of a one-family Standard Model.",
        "Леммы об уравнениях сокращения аномалий Стандартной модели с одним поколением.")
    add("Particles/StandardModel/Fermions", "Standard Model fermions", "Фермионы Стандартной модели",
        "The fermion representations of the Standard Model, including the down-type weak singlets.",
        "Фермионные представления Стандартной модели, включая нижние слабые синглеты.")
    add("Particles/StandardModel/GaugeGroup", "Standard Model gauge group", "Калибровочная группа Стандартной модели",
        "The Standard Model gauge group is the product of color SU(3), weak SU(2) and hypercharge U(1).",
        "Калибровочная группа Стандартной модели — произведение цветовой SU(3), слабой SU(2) и гиперзаряда U(1).")
    add("Particles/StandardModel/HiggsBoson", "Higgs field", "Поле Хиггса",
        "The Higgs field is the scalar doublet whose vacuum expectation value breaks electroweak symmetry.",
        "Поле Хиггса — скалярный дублет, вакуумное среднее которого нарушает электрослабую симметрию.")
    add("Particles/SuperSymmetry", "Supersymmetry", "Суперсимметрия",
        "Supersymmetry pairs bosonic and fermionic degrees of freedom and extends the Standard Model by superpartners.",
        "Суперсимметрия спаривает бозонные и фермионные степени свободы и расширяет Стандартную модель суперпартнерами.")
    add("Particles/SuperSymmetry/MSSMNu", "MSSM with right-handed neutrinos", "МССМ с правыми нейтрино",
        "The minimal supersymmetric Standard Model extended by right-handed neutrino supermultiplets.",
        "Минимальная суперсимметричная Стандартная модель, расширенная супермультиплетами правых нейтрино.")
    add("Particles/SuperSymmetry/MSSMNu/AnomalyCancellation", "MSSM neutrino anomaly solutions", "Решения аномалий МССМ с нейтрино",
        "Explicit solutions of the anomaly equations, including the solution denoted B3.",
        "Явные решения уравнений аномалий, включая решение, обозначенное B3.")
    add("Particles/SuperSymmetry/MSSMNu/AnomalyCancellation/OrthogY3B3", "Solutions orthogonal to Y3 and B3", "Решения, ортогональные Y3 и B3",
        "The family of anomaly solutions perpendicular to the charge vectors Y3 and B3.",
        "Семейство решений уравнений аномалий, перпендикулярных векторам зарядов Y3 и B3.")
    add("Particles/SuperSymmetry/N1", "N=1 chiral sector", "Киральный сектор N=1",
        "The N=1 chiral sector records the index, field content and conjugation data of a supersymmetric theory.",
        "Киральный сектор N=1 фиксирует индекс, состав полей и данные сопряжения суперсимметричной теории.")
    add("Particles/SuperSymmetry/SU5", "Supersymmetric SU(5)", "Суперсимметричная SU(5)",
        "Supersymmetric SU(5) is a grand-unified theory whose matter is labeled by SU(5) representations.",
        "Суперсимметричная SU(5) — теория великого объединения, материя которой помечена представлениями SU(5).")
    add("Particles/SuperSymmetry/SU5/ChargeSpectrum", "SU(5) charge spectrum", "Спектр зарядов SU(5)",
        "The charge spectrum lists the U(1) charges of SU(5) fields and which superpotential terms those charges allow.",
        "Спектр зарядов перечисляет заряды U(1) полей SU(5) и то, какие члены суперпотенциала эти заряды разрешают.")
    add("Particles/SuperSymmetry/SU5/ChargeSpectrum/MinimallyAllowsTerm", "Minimal charges allowing a term", "Минимальные заряды, разрешающие член",
        "A charge assignment that allows a given superpotential term and is minimal with that property.",
        "Назначение зарядов, которое разрешает данный член суперпотенциала и минимально этим свойством.")

    # Generalized probabilistic theories
    add("ProbabilisticTheory", "Generalized probabilistic theories", "Обобщенные вероятностные теории",
        "Generalized probabilistic theories describe physical systems by states, effects and channels, without assuming Hilbert space from the start.",
        "Обобщенные вероятностные теории описывают физические системы состояниями, эффектами и каналами, не предполагая гильбертово пространство с самого начала.",
        "quantum", "Foundations of quantum theory", "Основания квантовой теории")
    add("ProbabilisticTheory/CStarAlgebra", "Observables of a C*-algebra", "Наблюдаемые C*-алгебры",
        "The self-adjoint elements of a C*-algebra are the observables of an algebraic quantum system, ordered by the order unit.",
        "Самосопряженные элементы C*-алгебры — наблюдаемые алгебраической квантовой системы, упорядоченные единицей порядка.")
    add("ProbabilisticTheory/Channel", "Quantum channels", "Квантовые каналы",
        "A channel is a positive unital map sending states of one system to states of another, including covariant and reversible channels.",
        "Канал — положительное унитальное отображение, переводящее состояния одной системы в состояния другой, включая ковариантные и обратимые каналы.")
    add("ProbabilisticTheory/Effect", "Effects", "Эффекты",
        "An effect is a two-outcome measurement element: an observable between zero and the order unit.",
        "Эффект — элемент измерения с двумя исходами: наблюдаемая между нулем и единицей порядка.")
    add("ProbabilisticTheory/LocalNet", "Local nets of observables", "Локальные сети наблюдаемых",
        "A local net assigns an algebra of observables to each region, encoding locality in algebraic quantum theory.",
        "Локальная сеть сопоставляет каждой области алгебру наблюдаемых и тем самым кодирует локальность в алгебраической квантовой теории.")
    add("ProbabilisticTheory/LocalNet/Interaction", "Interactions on a local net", "Взаимодействия на локальной сети",
        "An interaction on a local net is a perturbation that couples the algebras of neighbouring regions.",
        "Взаимодействие на локальной сети — возмущение, связывающее алгебры соседних областей.")
    add("ProbabilisticTheory/OrderUnit", "Order-unit spaces", "Пространства с единицей порядка",
        "An order-unit space is an ordered vector space with a distinguished unit, the classical setting for effects and states.",
        "Пространство с единицей порядка — упорядоченное векторное пространство с выделенной единицей, классическая среда эффектов и состояний.")
    add("ProbabilisticTheory/StarAlgebra", "Star-algebra states", "Состояния *-алгебры",
        "States and observables of a *-algebra, including the condition that a state be tracial.",
        "Состояния и наблюдаемые *-алгебры, включая условие следовости состояния.")
    add("ProbabilisticTheory/State", "States", "Состояния",
        "A state is a positive normalized functional on observables, the general notion of which quantum states are a special case.",
        "Состояние — положительный нормированный функционал на наблюдаемых; квантовые состояния являются его частным случаем.")
    add("ProbabilisticTheory/Weight", "Weights", "Веса",
        "A weight is a positive functional that need not be normalized, used to extend states and compare them.",
        "Вес — положительный функционал, который не обязан быть нормированным; им расширяют и сравнивают состояния.")

    # QFT
    add("QFT", "Quantum field theory", "Квантовая теория поля",
        "Quantum field theory studies quantum systems whose degrees of freedom are fields, including their perturbative algebra and gauge anomalies.",
        "Квантовая теория поля изучает квантовые системы, степени свободы которых являются полями, включая пертурбативную алгебру и калибровочные аномалии.",
        "quantum")
    add("QFT/AnomalyCancellation", "Anomaly cancellation", "Сокращение аномалий",
        "Anomaly cancellation is the condition that gauge symmetries remain consistent after quantization.",
        "Сокращение аномалий — условие, при котором калибровочные симметрии остаются согласованными после квантования.")
    add("QFT/PerturbationTheory", "Perturbative quantum field theory", "Теория возмущений в квантовой теории поля",
        "Perturbation theory expands interacting fields around a free theory, starting from creation and annihilation parts.",
        "Теория возмущений разлагает взаимодействующие поля вокруг свободной теории, начиная с частей рождения и уничтожения.")
    add("QFT/PerturbationTheory/FeynmanDiagrams", "Feynman diagrams", "Диаграммы Фейнмана",
        "Feynman diagrams are the graphical expansion of perturbative amplitudes.",
        "Диаграммы Фейнмана — графическое разложение пертурбативных амплитуд.")
    add("QFT/PerturbationTheory/FieldOpFreeAlgebra", "Free algebra of field operators", "Свободная алгебра полевых операторов",
        "The free algebra generated by creation and annihilation operators before relations of statistics are imposed.",
        "Свободная алгебра, порожденная операторами рождения и уничтожения, до наложения соотношений статистики.")
    add("QFT/PerturbationTheory/FieldSpecification", "Field specification", "Задание поля",
        "A field specification records the species, spin and charges of a field that enters a perturbative theory.",
        "Задание поля фиксирует сорт, спин и заряды поля, входящего в пертурбативную теорию.")
    add("QFT/PerturbationTheory/FieldStatistics", "Field statistics", "Статистика поля",
        "Field statistics distinguishes bosonic and fermionic fields and the signs their exchange produces.",
        "Статистика поля различает бозонные и фермионные поля и знаки, которые дает их перестановка.")
    add("QFT/PerturbationTheory/Koszul", "Koszul sign", "Знак Кошуля",
        "The Koszul sign is the sign picked up when graded field operators are reordered.",
        "Знак Кошуля — знак, возникающий при перестановке градуированных полевых операторов.")
    add("QFT/PerturbationTheory/WickAlgebra", "Wick algebra", "Алгебра Вика",
        "The Wick algebra is the operator algebra in which normal-ordered products are the basic elements.",
        "Алгебра Вика — операторная алгебра, базисными элементами которой служат нормально упорядоченные произведения.")
    add("QFT/PerturbationTheory/WickAlgebra/NormalOrder", "Normal ordering", "Нормальное упорядочение",
        "Normal ordering moves annihilation operators to the right of creation operators.",
        "Нормальное упорядочение переносит операторы уничтожения вправо от операторов рождения.")
    add("QFT/PerturbationTheory/WickContraction", "Wick contractions", "Свертки Вика",
        "A Wick contraction pairs a creation operator with an annihilation operator inside a product.",
        "Свертка Вика спаривает оператор рождения с оператором уничтожения внутри произведения.")
    add("QFT/PerturbationTheory/WickContraction/Sign", "Contraction sign", "Знак свертки",
        "The sign of a Wick contraction records the fermion exchanges needed to bring the contracted operators together.",
        "Знак свертки Вика учитывает фермионные перестановки, нужные чтобы свести свертываемые операторы.")
    add("QFT/QED", "Quantum electrodynamics", "Квантовая электродинамика",
        "Quantum electrodynamics is the quantum field theory of the electromagnetic interaction, a pure U(1) gauge theory coupled to charged fermions.",
        "Квантовая электродинамика — квантовая теория электромагнитного взаимодействия: калибровочная теория U(1), связанная с заряженными фермионами.")
    add("QFT/QED/AnomalyCancellation", "QED anomaly cancellation", "Сокращение аномалий КЭД",
        "Anomaly cancellation for a theory whose only gauge group is U(1).",
        "Сокращение аномалий теории, единственная калибровочная группа которой — U(1).")
    add("QFT/QED/AnomalyCancellation/Even", "Even-charge QED anomalies", "Аномалии КЭД при четном числе зарядов",
        "The linear solutions of the even-dimensional anomaly equations, split into planes that satisfy the cancellation conditions.",
        "Линейные решения уравнений аномалий в четном случае, разложенные на плоскости, удовлетворяющие условиям сокращения.")
    add("QFT/QED/AnomalyCancellation/LowDim", "Low-dimensional QED anomalies", "Аномалии КЭД малой размерности",
        "The pure U(1) anomaly problem with a single fermion, the lowest-dimensional case.",
        "Задача об аномалии чистой группы U(1) с одним фермионом, случай наименьшей размерности.")
    add("QFT/QED/AnomalyCancellation/Odd", "Odd-charge QED anomalies", "Аномалии КЭД при нечетном числе зарядов",
        "The linear solutions of the odd-dimensional anomaly equations, split into planes that satisfy the cancellation conditions.",
        "Линейные решения уравнений аномалий в нечетном случае, разложенные на плоскости, удовлетворяющие условиям сокращения.")

    # Quantum mechanics
    add("QuantumMechanics", "Quantum mechanics", "Квантовая механика",
        "Quantum mechanics studies physical systems whose states are vectors or density operators and whose predictions are expectation values.",
        "Квантовая механика изучает физические системы, состояния которых суть векторы или операторы плотности, а предсказания — средние значения.",
        "quantum")
    add("QuantumMechanics/Blackbody", "Black-body radiation", "Излучение абсолютно черного тела",
        "Black-body radiation is the thermal electromagnetic spectrum of a perfect absorber. Physlib formalizes Planck's law.",
        "Излучение абсолютно черного тела — тепловой электромагнитный спектр идеального поглотителя. В Physlib формализован закон Планка.")
    add("QuantumMechanics/FreeParticle", "Quantum free particle", "Квантовая свободная частица",
        "The quantum free particle is a particle on Euclidean space with a purely kinetic Hamiltonian.",
        "Квантовая свободная частица — частица в евклидовом пространстве с чисто кинетическим гамильтонианом.")
    add("QuantumMechanics/HarmonicOscillator", "Quantum harmonic oscillator", "Квантовый гармонический осциллятор",
        "The quantum harmonic oscillator is the quantized linear oscillator, with a discrete and bounded-below energy spectrum.",
        "Квантовый гармонический осциллятор — квантованный линейный осциллятор с дискретным и ограниченным снизу спектром энергии.")
    add("QuantumMechanics/HarmonicOscillator/OneDimension", "One-dimensional quantum harmonic oscillator", "Одномерный квантовый гармонический осциллятор",
        "The one-dimensional quantum harmonic oscillator, the standard solvable model with number states.",
        "Одномерный квантовый гармонический осциллятор — стандартная решаемая модель с числовыми состояниями.")
    add("QuantumMechanics/HilbertSpaces", "Hilbert spaces of quantum systems", "Гильбертовы пространства квантовых систем",
        "The Hilbert space is the state space of a quantum system. Subsections construct it for finite, one-dimensional and higher-dimensional systems.",
        "Гильбертово пространство — пространство состояний квантовой системы. Подразделы строят его для конечных, одномерных и многомерных систем.")
    add("QuantumMechanics/HilbertSpaces/FiniteTarget", "Finite-dimensional Hilbert space", "Конечномерное гильбертово пространство",
        "The Hilbert space of a quantum system whose target, such as spin, is finite-dimensional.",
        "Гильбертово пространство квантовой системы, мишень которой, например спин, конечномерна.")
    add("QuantumMechanics/HilbertSpaces/OneDimension", "Hilbert space on the line", "Гильбертово пространство на прямой",
        "The Hilbert space of wavefunctions for one-dimensional quantum mechanics.",
        "Гильбертово пространство волновых функций одномерной квантовой механики.")
    add("QuantumMechanics/HilbertSpaces/SpaceD", "Hilbert space on Space d", "Гильбертово пространство на Space d",
        "The Hilbert space of a particle moving in d-dimensional Euclidean space.",
        "Гильбертово пространство частицы, движущейся в d-мерном евклидовом пространстве.")
    add("QuantumMechanics/HilbertSpaces/TensorProducts", "Tensor products of Hilbert spaces", "Тензорные произведения гильбертовых пространств",
        "The completed tensor product combines the Hilbert spaces of subsystems into the space of a composite system.",
        "Пополненное тензорное произведение собирает гильбертовы пространства подсистем в пространство составной системы.")
    add("QuantumMechanics/Hydrogen", "Hydrogen atom", "Атом водорода",
        "The hydrogen atom is the bound state of one electron in the Coulomb field of a proton, the basic solvable atom.",
        "Атом водорода — связанное состояние электрона в кулоновском поле протона, основной решаемый атом.")
    add("QuantumMechanics/InfiniteSquareWell", "Infinite square well", "Бесконечная потенциальная яма",
        "The infinite square well confines a particle to an interval by infinite walls and has sinusoidal energy eigenfunctions.",
        "Бесконечная потенциальная яма удерживает частицу на отрезке бесконечными стенками и имеет синусоидальные собственные функции энергии.")
    add("QuantumMechanics/Operators", "Quantum operators", "Квантовые операторы",
        "Operators represent observables and symmetries. This section begins with angular momentum.",
        "Операторы представляют наблюдаемые и симметрии. Раздел начинается с момента импульса.")
    add("QuantumMechanics/Operators/AngularMomentum", "Three-dimensional angular momentum", "Трехмерный момент импульса",
        "Angular momentum in three dimensions, its components and their commutation relations.",
        "Момент импульса в трех измерениях, его компоненты и их коммутационные соотношения.")
    add("QuantumMechanics/Operators/OneDimension", "One-dimensional commutation relations", "Одномерные коммутационные соотношения",
        "Canonical commutation relations of position and momentum in one dimension.",
        "Канонические коммутационные соотношения координаты и импульса в одном измерении.")
    add("QuantumMechanics/Operators/SpectralTheory", "Spectral theory of observables", "Спектральная теория наблюдаемых",
        "Spectral theory for closed operators, the mathematical form of the statement that an observable has a spectrum of outcomes.",
        "Спектральная теория замкнутых операторов — математическая форма утверждения, что у наблюдаемой есть спектр исходов.")
    add("QuantumMechanics/Operators/StateObservables", "Expectation values", "Средние значения",
        "Expectation values and centered fluctuations of an observable in a state.",
        "Средние значения и центрированные флуктуации наблюдаемой в состоянии.")
    add("QuantumMechanics/PoschlTeller", "Poschl-Teller potential", "Потенциал Пешля-Теллера",
        "The one-dimensional Poschl-Teller potential is a reflectionless solvable potential of quantum mechanics.",
        "Одномерный потенциал Пешля-Теллера — безотражательный решаемый потенциал квантовой механики.")
    add("QuantumMechanics/QuantumSystem", "Quantum system", "Квантовая система",
        "A quantum system is the abstract object consisting of a state space, observables and a rule of time evolution.",
        "Квантовая система — абстрактный объект из пространства состояний, наблюдаемых и закона эволюции во времени.")
    add("QuantumMechanics/RectangularBarrier", "Rectangular potential barrier", "Прямоугольный потенциальный барьер",
        "The rectangular barrier is the standard one-dimensional scattering problem, including tunneling.",
        "Прямоугольный барьер — стандартная одномерная задача рассеяния, включая туннелирование.")

    # Relativity
    add("Relativity", "Relativity", "Теория относительности",
        "Relativity studies the Lorentzian structure of spacetime, its symmetry group, and the spinors and tensors built on it.",
        "Теория относительности изучает лоренцеву структуру пространства-времени, ее группу симметрии и построенные на ней спиноры и тензоры.",
        "region")
    add("Relativity/Bispinors", "Bispinors", "Биспиноры",
        "Bispinors are the four-component spinors of the Dirac representation of the Lorentz group.",
        "Биспиноры — четырехкомпонентные спиноры дираковского представления группы Лоренца.")
    add("Relativity/Bispinors/Pauli", "Pauli matrices as Lorentz tensors", "Матрицы Паули как лоренцевы тензоры",
        "The Pauli matrices realized as Lorentz tensors, linking SU(2) spinors with spacetime vectors.",
        "Матрицы Паули, реализованные как лоренцевы тензоры и связывающие спиноры SU(2) с векторами пространства-времени.")
    add("Relativity/Causality", "Causal structure", "Причинная структура",
        "Causal structure classifies Lorentz vectors as timelike, lightlike or spacelike and fixes which events can influence which.",
        "Причинная структура делит лоренцевы векторы на времениподобные, светоподобные и пространственноподобные и фиксирует, какие события могут влиять друг на друга.")
    add("Relativity/Fermions", "Relativistic fermions", "Релятивистские фермионы",
        "Relativistic fermions are spinor fields transforming under the Lorentz group, specialized below to Dirac and Weyl spinors.",
        "Релятивистские фермионы — спинорные поля, преобразующиеся по группе Лоренца; ниже выделены спиноры Дирака и Вейля.")
    add("Relativity/Fermions/Dirac", "Dirac fermions", "Фермионы Дирака",
        "Dirac fermions are four-component spinors describing a massive relativistic fermion and its antiparticle.",
        "Фермионы Дирака — четырехкомпонентные спиноры, описывающие массивный релятивистский фермион и его античастицу.")
    add("Relativity/Fermions/Weyl", "Weyl fermions", "Фермионы Вейля",
        "Weyl fermions are two-component chiral spinors. This section includes their contraction.",
        "Фермионы Вейля — двухкомпонентные киральные спиноры. Раздел включает их свертку.")
    add("Relativity/LorentzAlgebra", "Lorentz algebra", "Алгебра Лоренца",
        "The Lorentz algebra is the Lie algebra of infinitesimal Lorentz transformations.",
        "Алгебра Лоренца — алгебра Ли бесконечно малых преобразований Лоренца.")
    add("Relativity/LorentzGroup", "Lorentz group", "Группа Лоренца",
        "The Lorentz group is the group of linear transformations preserving the Minkowski quadratic form.",
        "Группа Лоренца — группа линейных преобразований, сохраняющих квадратичную форму Минковского.")
    add("Relativity/LorentzGroup/Boosts", "Lorentz boosts", "Лоренцевы бусты",
        "A boost is a Lorentz transformation relating two inertial frames with a relative velocity, and its action on Lorentz vectors.",
        "Буст — преобразование Лоренца, связывающее две инерциальные системы с относительной скоростью, и его действие на лоренцевы векторы.")
    add("Relativity/LorentzGroup/Orthochronous", "Orthochronous Lorentz group", "Ортохронная группа Лоренца",
        "The orthochronous Lorentz group preserves the direction of time.",
        "Ортохронная группа Лоренца сохраняет направление времени.")
    add("Relativity/LorentzGroup/Restricted", "Restricted Lorentz group", "Собственная ортохронная группа Лоренца",
        "The restricted Lorentz group preserves both orientation and the direction of time.",
        "Собственная ортохронная группа Лоренца сохраняет и ориентацию, и направление времени.")
    add("Relativity/PauliMatrices", "Pauli matrices", "Матрицы Паули",
        "The Pauli matrices are the three Hermitian generators of SU(2), used as the bridge between spin and spatial rotations.",
        "Матрицы Паули — три эрмитовы образующие группы SU(2), мост между спином и пространственными вращениями.")
    add("Relativity/SL2C", "SL(2,C) cover of the Lorentz group", "Накрытие SL(2,C) группы Лоренца",
        "SL(2,C) is the double cover of the restricted Lorentz group. This section includes rotations about the coordinate axes.",
        "SL(2,C) — двулистное накрытие собственной ортохронной группы Лоренца. Раздел включает вращения вокруг координатных осей.")
    add("Relativity/Special", "Special relativity", "Специальная теория относительности",
        "Special relativity is the physics of Minkowski spacetime, including proper time along a worldline.",
        "Специальная теория относительности — физика пространства-времени Минковского, включая собственное время вдоль мировой линии.")
    add("Relativity/Special/TwinParadox", "Twin paradox", "Парадокс близнецов",
        "The twin paradox compares the proper time of two worldlines with the same endpoints and different accelerations.",
        "Парадокс близнецов сравнивает собственное время двух мировых линий с общими концами и разным ускорением.")
    add("Relativity/Tensors", "Lorentz tensors", "Лоренцевы тензоры",
        "Lorentz tensors are multilinear objects transforming under the Lorentz group.",
        "Лоренцевы тензоры — полилинейные объекты, преобразующиеся по группе Лоренца.")
    add("Relativity/Tensors/ComplexTensor", "Complex Lorentz tensors", "Комплексные лоренцевы тензоры",
        "Complex Lorentz tensors are the complex-linear tensors of Minkowski space.",
        "Комплексные лоренцевы тензоры — комплексно-линейные тензоры пространства Минковского.")
    add("Relativity/Tensors/ComplexTensor/Matrix", "Products of complex Lorentz vectors", "Произведения комплексных лоренцевых векторов",
        "Tensor products of two complex Lorentz vectors, the rank-two complex tensors.",
        "Тензорные произведения двух комплексных лоренцевых векторов, комплексные тензоры ранга два.")
    add("Relativity/Tensors/ComplexTensor/Metrics", "Complex Minkowski metric", "Комплексная метрика Минковского",
        "The Minkowski metric realized as a complex Lorentz tensor.",
        "Метрика Минковского, реализованная как комплексный лоренцев тензор.")
    add("Relativity/Tensors/ComplexTensor/Units", "Complex unit tensors", "Комплексные единичные тензоры",
        "Unit tensors for the complex Lorentz tensor algebra.",
        "Единичные тензоры комплексной лоренцевой тензорной алгебры.")
    add("Relativity/Tensors/ComplexTensor/Vector", "Complex Lorentz vectors", "Комплексные лоренцевы векторы",
        "Vectors of complexified Minkowski space transforming under the Lorentz group.",
        "Векторы комплексифицированного пространства Минковского, преобразующиеся по группе Лоренца.")
    add("Relativity/Tensors/ComponentIdx", "Tensor component indices", "Индексы компонент тензора",
        "Component indices name the slots of a tensor in a chosen Lorentz frame.",
        "Индексы компонент именуют позиции тензора в выбранной лоренцевой системе.")
    add("Relativity/Tensors/Conjugation", "Tensor conjugation", "Сопряжение тензоров",
        "Conjugation is the real structure on a complex tensor species.",
        "Сопряжение — вещественная структура на сорте комплексных тензоров.")
    add("Relativity/Tensors/Contraction", "Tensor contraction", "Свертка тензоров",
        "Contraction pairs a vector index with a covector index and sums over it.",
        "Свертка спаривает индекс вектора с индексом ковектора и суммирует по нему.")
    add("Relativity/Tensors/LeviCivita", "Lorentz Levi-Civita tensor", "Лоренцев тензор Леви-Чивиты",
        "The Levi-Civita tensor as a real Lorentz tensor, the volume form of Minkowski space.",
        "Тензор Леви-Чивиты как вещественный лоренцев тензор, форма объема пространства Минковского.")
    add("Relativity/Tensors/RealTensor", "Real Lorentz tensors", "Вещественные лоренцевы тензоры",
        "Real Lorentz tensors are the real multilinear tensors of Minkowski space.",
        "Вещественные лоренцевы тензоры — вещественные полилинейные тензоры пространства Минковского.")
    add("Relativity/Tensors/RealTensor/CoVector", "Lorentz covectors", "Лоренцевы ковекторы",
        "A Lorentz covector is a real linear form on Minkowski space.",
        "Лоренцев ковектор — вещественная линейная форма на пространстве Минковского.")
    add("Relativity/Tensors/RealTensor/Contraction", "Real Lorentz contractions", "Свертки вещественных лоренцевых тензоров",
        "Components of contractions of real Lorentz tensors, including the cross contraction.",
        "Компоненты сверток вещественных лоренцевых тензоров, включая перекрестную свертку.")
    add("Relativity/Tensors/RealTensor/Matrix", "Products of real Lorentz vectors", "Произведения вещественных лоренцевых векторов",
        "Tensor products of two real Lorentz vectors.",
        "Тензорные произведения двух вещественных лоренцевых векторов.")
    add("Relativity/Tensors/RealTensor/Metrics", "Real Minkowski metric", "Вещественная метрика Минковского",
        "The Minkowski metric realized as a real Lorentz tensor.",
        "Метрика Минковского, реализованная как вещественный лоренцев тензор.")
    add("Relativity/Tensors/RealTensor/Representation", "Contractions of vectors and covectors", "Свертки векторов и ковекторов",
        "The pairing of a real Lorentz vector with a covector.",
        "Спаривание вещественного лоренцева вектора с ковектором.")
    add("Relativity/Tensors/RealTensor/Units", "Real unit tensors", "Вещественные единичные тензоры",
        "Unit tensors for the real Lorentz tensor algebra.",
        "Единичные тензоры вещественной лоренцевой тензорной алгебры.")
    add("Relativity/Tensors/RealTensor/Vector", "Lorentz vectors", "Лоренцевы векторы",
        "Real vectors of Minkowski space transforming under the Lorentz group.",
        "Вещественные векторы пространства Минковского, преобразующиеся по группе Лоренца.")
    add("Relativity/Tensors/RealTensor/Vector/Pre", "Preliminary Lorentz vectors", "Предварительные лоренцевы векторы",
        "The preliminary construction of real Lorentz vectors, before the public vector API.",
        "Предварительная конструкция вещественных лоренцевых векторов, до публичного интерфейса векторов.")
    add("Relativity/Tensors/RealTensor/Velocity", "Lorentz velocities", "Лоренцевы скорости",
        "A Lorentz velocity is a future-directed timelike vector, the relativistic replacement of a three-velocity.",
        "Лоренцева скорость — направленный в будущее времениподобный вектор, релятивистская замена трехмерной скорости.")
    add("Relativity/Tensors/TensorSpecies", "Tensor species", "Сорта тензоров",
        "A tensor species classifies tensors by the pattern of vector and covector slots they carry.",
        "Сорт тензора классифицирует тензоры по набору векторных и ковекторных позиций.")

    # Space and time
    add("SpaceAndTime", "Space and time", "Пространство и время",
        "Space and time are the arenas of physical processes: reference frames, Euclidean space, time, and Galilean symmetry.",
        "Пространство и время — арены физических процессов: системы отсчета, евклидово пространство, время и галилеева симметрия.",
        "region", "Foundations of spacetime physics", "Основания физики пространства и времени")
    add("SpaceAndTime/GalileanGroup", "Galilean group", "Группа Галилея",
        "The Galilean group is the symmetry group of Newtonian space and time: translations, rotations and boosts.",
        "Группа Галилея — группа симметрии ньютоновых пространства и времени: переносы, вращения и бусты.")
    add("SpaceAndTime/Space", "Physical space", "Физическое пространство",
        "Physical space is the Euclidean space in which positions of classical bodies are recorded.",
        "Физическое пространство — евклидово пространство, в котором записывают положения классических тел.")
    add("SpaceAndTime/Space/Derivatives", "Spatial derivatives", "Пространственные производные",
        "Derivatives of fields and maps defined on physical space.",
        "Производные полей и отображений, заданных на физическом пространстве.")
    add("SpaceAndTime/Space/EuclideanGroup", "Euclidean group", "Евклидова группа",
        "The Euclidean group is the group of rigid motions of space, and its action on points of space.",
        "Евклидова группа — группа жестких движений пространства и ее действие на точки пространства.")
    add("SpaceAndTime/Space/Integrals", "Spatial integrals", "Интегралы по пространству",
        "Integrals of scalar and vector fields over regions of physical space.",
        "Интегралы скалярных и векторных полей по областям физического пространства.")
    add("SpaceAndTime/Space/Norm", "Norm on space", "Норма в пространстве",
        "The Euclidean norm measures distances in physical space.",
        "Евклидова норма измеряет расстояния в физическом пространстве.")
    add("SpaceAndTime/SpaceTime", "Spacetime", "Пространство-время",
        "Spacetime is the joint arena of places and instants, before a choice between Galilean and Lorentzian structure.",
        "Пространство-время — совместная арена мест и мгновений, еще до выбора между галилеевой и лоренцевой структурой.")
    add("SpaceAndTime/SpaceTime/SpaceTimeAlgebra", "Spacetime algebra", "Алгебра пространства-времени",
        "The spacetime algebra is the Clifford algebra generated by spacetime vectors.",
        "Алгебра пространства-времени — алгебра Клиффорда, порожденная векторами пространства-времени.")
    add("SpaceAndTime/SpaceTime/SpaceTimeDerivAlgebra", "Spacetime derivative algebra", "Алгебра пространственно-временных производных",
        "The action of spacetime series on symbols for derivatives.",
        "Действие рядов по пространству-времени на символы производных.")
    add("SpaceAndTime/Time", "Time", "Время",
        "Time is the one-dimensional parameter of classical and relativistic evolution.",
        "Время — одномерный параметр классической и релятивистской эволюции.")
    add("SpaceAndTime/TimeAndSpace", "Fields on time and space", "Поля на времени и пространстве",
        "Functions and distributions whose arguments are a time and a point of space.",
        "Функции и распределения, аргументами которых служат момент времени и точка пространства.")
    add("SpaceAndTime/TimeAndSpace/EuclideanGroup", "Euclidean action on time and space", "Евклидово действие на времени и пространстве",
        "The action of the Euclidean group on fields defined over time and space.",
        "Действие евклидовой группы на поля, заданные на времени и пространстве.")
    add("SpaceAndTime/WaveVectorSpace", "Wave-vector space", "Пространство волновых векторов",
        "Wave-vector space is the Fourier-dual of physical space, where a field is described by its wave vectors.",
        "Пространство волновых векторов — фурье-двойственное физическому пространству, где поле описывают его волновыми векторами.")

    # Statistical mechanics and thermodynamics
    add("StatisticalMechanics", "Statistical mechanics", "Статистическая механика",
        "Statistical mechanics derives thermodynamic qualities from the distribution of microscopic states, beginning with the Boltzmann constant.",
        "Статистическая механика выводит термодинамические качества из распределения микросостояний; раздел начинается с постоянной Больцмана.",
        "process")
    add("StatisticalMechanics/CanonicalEnsemble", "Canonical ensemble", "Канонический ансамбль",
        "The canonical ensemble is the distribution of a system at fixed temperature in contact with a heat bath.",
        "Канонический ансамбль — распределение системы при фиксированной температуре в контакте с термостатом.")
    add("StatisticalMechanics/MicroCanonicalEnsemble", "Microcanonical ensemble", "Микроканонический ансамбль",
        "The microcanonical ensemble is the uniform distribution over the states of a fixed energy.",
        "Микроканонический ансамбль — равномерное распределение по состояниям фиксированной энергии.")
    add("StringTheory", "String theory", "Теория струн",
        "String theory studies extended one-dimensional objects whose vibrational modes reproduce particles, including their F-theory compactifications.",
        "Теория струн изучает протяженные одномерные объекты, колебательные моды которых воспроизводят частицы, включая компактификации F-теории.",
        "quantum")
    add("StringTheory/FTheory", "F-theory", "F-теория",
        "F-theory is a geometric formulation of type IIB string theory whose varying axio-dilaton is encoded in an elliptic fibration.",
        "F-теория — геометрическая формулировка струнной теории типа IIB, в которой переменный аксио-дилатон закодирован эллиптическим расслоением.")
    add("StringTheory/FTheory/SU5", "F-theory SU(5) models", "Модели F-теории с группой SU(5)",
        "F-theory compactifications with an SU(5) gauge group, used as grand-unified particle models.",
        "Компактификации F-теории с калибровочной группой SU(5), используемые как модели великого объединения.")
    add("StringTheory/FTheory/SU5/Charges", "F-theory SU(5) charges", "Заряды F-теории SU(5)",
        "Gauge charges of matter in F-theory SU(5) models, constrained by anomaly cancellation.",
        "Калибровочные заряды материи в моделях F-теории SU(5), ограниченные сокращением аномалий.")
    add("StringTheory/FTheory/SU5/Fluxes", "F-theory fluxes", "Потоки F-теории",
        "Fluxes of representations in an F-theory SU(5) model determine the chiral spectrum.",
        "Потоки представлений в модели F-теории SU(5) определяют киральный спектр.")
    add("StringTheory/FTheory/SU5/Fluxes/NoExotics", "No chiral exotics", "Отсутствие киральных экзотических состояний",
        "Constraints on chiral indices coming from the requirement that a model have no chiral exotic matter.",
        "Ограничения на киральные индексы, следующие из требования, чтобы в модели не было киральной экзотической материи.")
    add("StringTheory/FTheory/SU5/Quanta", "F-theory quanta", "Кванты представлений F-теории",
        "Quanta of representations count the flux units assigned to each SU(5) representation.",
        "Кванты представлений считают единицы потока, приписанные каждому представлению SU(5).")
    add("Thermodynamics", "Thermodynamics", "Термодинамика",
        "Thermodynamics studies heat, work and the equilibrium qualities of macroscopic systems, such as temperature and entropy.",
        "Термодинамика изучает тепло, работу и равновесные качества макроскопических систем, такие как температура и энтропия.",
        "process")
    add("Thermodynamics/IdealGas", "Ideal gas", "Идеальный газ",
        "The ideal gas is the thermodynamic system of non-interacting particles, with its entropy and adiabatic relations.",
        "Идеальный газ — термодинамическая система невзаимодействующих частиц, с ее энтропией и адиабатическими соотношениями.")
    add("Thermodynamics/Temperature", "Temperature", "Температура",
        "Temperature is the intensive thermal quality that equilibrates between systems in thermal contact.",
        "Температура — интенсивное тепловое качество, которое выравнивается между системами в тепловом контакте.",
        "quality")

    # Units
    add("Units", "Physical dimensions and units", "Физические размерности и единицы",
        "Dimensions and units are the symbolic system used to report physical qualities. The qualities themselves are not the unit symbols.",
        "Размерности и единицы — символическая система, которой записывают физические качества. Сами качества не тождественны символам единиц.",
        "information", "Metrology", "Метрология")
    add("Units/WithDim", "Dimension-tagged quantities", "Величины с размерной пометкой",
        "Dimension-tagged quantities carry their dimension in the type, so that adding a length to a mass is rejected before evaluation.",
        "Величины с размерной пометкой несут размерность в типе, поэтому сложение длины с массой отвергается еще до вычисления.")


ALIASES = {
    "ClassicalMechanics": ["Newtonian mechanics", "analytical mechanics", "механика Ньютона", "аналитическая механика"],
    "ClassicalMechanics/HamiltonianMechanics": ["Hamiltonian formalism", "гамильтонов формализм"],
    "ClassicalMechanics/Lagrangian": ["Lagrangian formalism", "лагранжев формализм"],
    "ClassicalMechanics/HarmonicOscillator": ["simple harmonic oscillator", "простой гармонический осциллятор"],
    "Electromagnetism": ["classical electrodynamics", "классическая электродинамика"],
    "FluidDynamics": ["hydrodynamics", "гидроаэромеханика"],
    "CondensedMatter": ["condensed-matter physics", "физика твердого тела"],
    "QuantumMechanics": ["wave mechanics", "волновая механика"],
    "QFT": ["quantum theory of fields", "КТП"],
    "QFT/QED": ["QED", "КЭД"],
    "Relativity/Special": ["special theory of relativity", "СТО"],
    "Particles": ["high-energy physics", "физика высоких энергий"],
    "Particles/StandardModel": ["SM", "СМ"],
    "StatisticalMechanics": ["statistical physics", "статистическая физика"],
    "Thermodynamics": ["classical thermodynamics", "классическая термодинамика"],
    "Cosmology/FLRW": ["Friedmann-Lemaitre-Robertson-Walker cosmology", "космология Фридмана"],
    "Units": ["metrology", "SI quantities", "система единиц"],
    "SpaceAndTime": ["spacetime foundations", "пространство-время"],
    "LatticeQFT": ["lattice field theory", "решеточная КТП"],
    "ProbabilisticTheory": ["GPT", "operational probabilistic theory", "операциональные вероятностные теории"],
    "Mathematics": ["Physlib mathematics", "служебная математика Physlib"],
}


def esc(text: str) -> str:
    return text.replace("\\", "\\\\").replace('"', '\\"')


def directories() -> list[str]:
    found = [p.relative_to(PHYS_SRC).as_posix() for p in PHYS_SRC.rglob("*") if p.is_dir()]
    return sorted(found)


def root_kind(path: str) -> str:
    top = path.split("/", 1)[0]
    if top == "Mathematics":
        return "mathematics"
    if top == "Meta":
        return "meta"
    return "physics"


def class_id(path: str) -> str:
    return path.replace("/", ".")


def parent_class(path: str) -> str:
    if "/" in path:
        return "phys:" + class_id(path.rsplit("/", 1)[0])
    kind = root_kind(path)
    if kind == "physics":
        return "phys:Physics"
    return "interp:Domain"


def build_rows() -> dict[str, dict]:
    rows = {row[0]: row for row in ROWS}
    missing = sorted(set(directories()) - set(rows))
    extra = sorted(set(rows) - set(directories()))
    if missing or extra:
        raise SystemExit(f"domain rows do not match Physlib directories\nmissing={missing}\nextra={extra}")
    by_path = {}
    for path, en, ru, gloss_en, gloss_ru, bfo, sug_en, sug_ru in ROWS:
        by_path[path] = {
            "en": en, "ru": ru, "gloss_en": gloss_en, "gloss_ru": gloss_ru,
            "bfo": bfo, "sug_en": sug_en, "sug_ru": sug_ru,
        }
    for path, row in by_path.items():
        if not row["bfo"]:
            top = path.split("/", 1)[0]
            row["bfo"] = by_path[top]["bfo"]
        if not row["sug_en"]:
            if "/" not in path:
                row["sug_en"], row["sug_ru"] = "Physics", "Физика"
            else:
                parent = path.rsplit("/", 1)[0]
                row["sug_en"] = by_path[parent]["en"]
                row["sug_ru"] = by_path[parent]["ru"]
    return by_path


def emit_phys(rows: dict[str, dict]) -> None:
    destination = OUT / "interpretation" / "phys"
    destination.mkdir(parents=True, exist_ok=True)
    lines = [
        "@prefix phys: <https://scilib.ai/ontology/interpretation/phys#> .",
        "@prefix interp: <https://scilib.ai/ontology/interpretation#> .",
        "@prefix math: <https://scilib.ai/ontology/interpretation/math#> .",
        "@prefix owl: <http://www.w3.org/2002/07/owl#> .",
        "@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .",
        "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .",
        "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .",
        "@prefix dcterms: <http://purl.org/dc/terms/> .",
        "@base <https://scilib.ai/ontology/interpretation/phys#> .",
        "",
        "<https://scilib.ai/ontology/interpretation/phys> rdf:type owl:Ontology ;",
        "    owl:versionIRI <https://scilib.ai/ontology/interpretation/phys/1.0.1> ;",
        "    owl:imports <https://scilib.ai/ontology/interpretation/1.0.0> ;",
        '    dcterms:created "2026-11-28"^^xsd:date ;',
        "    dcterms:license <https://creativecommons.org/licenses/by/4.0/> ;",
        '    dcterms:publisher "SciLib.ai" ;',
        '    phys:sourceLibrary "leanprover-community/physlib" ;',
        '    phys:sourceCommit "89365c87643c000fa95262a07a9cf8498afef719" ;',
        '    rdfs:label "Physics Domain Taxonomy"@en ,',
        '               "Таксономия физического домена"@ru ;',
        '    rdfs:comment "Physics domain taxonomy aligned with the Physlib directory tree and with academic names of physics sections. Classes are fields of inquiry, subclasses of interp:Domain. BFO is used only as a reading of what a field studies: a domain class is not itself a BFO process, quality, region or material entity. Mathematics and library infrastructure are disjoint from Physics. This module does not contain the Physlib dependency graph."@en ,',
        '                 "Таксономия физического домена, согласованная с деревом каталогов Physlib и с академическими названиями разделов физики. Классы — области исследования, подклассы interp:Domain. BFO используется только как чтение того, что изучает область: класс домена сам не является процессом, качеством, областью или материальной сущностью BFO. Математика и инфраструктура библиотеки дизъюнктны с физикой. Этот модуль не содержит граф зависимостей Physlib."@ru ;',
        '    rdfs:seeAlso <http://purl.obolibrary.org/obo/bfo.owl> ;',
        '    owl:versionInfo "1.0.1" .',
        "",
        "phys:physlibPath rdf:type owl:AnnotationProperty ;",
        '    rdfs:label "Physlib folder path"@en , "Путь к папке в Physlib"@ru .',
        "phys:physlibFolderName rdf:type owl:AnnotationProperty ;",
        '    rdfs:label "Physlib folder name"@en , "Имя папки в Physlib"@ru .',
        "phys:possibleAlias rdf:type owl:AnnotationProperty ;",
        '    rdfs:label "Possible alias"@en , "Возможный псевдоним"@ru .',
        "phys:suggestedParentConceptEn rdf:type owl:AnnotationProperty ;",
        '    rdfs:label "Suggested parent concept (English)"@en , "Предлагаемое родительское понятие (английский)"@ru .',
        "phys:suggestedParentConceptRu rdf:type owl:AnnotationProperty ;",
        '    rdfs:label "Suggested parent concept (Russian)"@en , "Предлагаемое родительское понятие (русский)"@ru .',
        "phys:bfoReading rdf:type owl:AnnotationProperty ;",
        '    rdfs:label "BFO reading"@en , "Чтение в терминах BFO"@ru ;',
        '    rdfs:comment "What the domain studies in Basic Formal Ontology. Not a subclass axiom."@en ,',
        '                 "Что изучает домен в Basic Formal Ontology. Это не аксиома подкласса."@ru .',
        "phys:sourceLibrary rdf:type owl:AnnotationProperty ;",
        '    rdfs:label "Source library"@en , "Библиотека-источник"@ru .',
        "phys:sourceCommit rdf:type owl:AnnotationProperty ;",
        '    rdfs:label "Source commit"@en , "Коммит источника"@ru .',
        "",
        "phys:Physics rdf:type owl:Class ;",
        "    rdfs:subClassOf interp:Domain ;",
        f'    <http://purl.org/dc/elements/1.1/creator> "{CREATOR}" ;',
        f'    <http://purl.org/dc/elements/1.1/date> "{DATE}"^^xsd:dateTime ;',
        '    rdfs:label "Physics"@en , "Физика"@ru ;',
        '    rdfs:comment "Physics as a field of inquiry. Subclasses follow the Physlib library and carry academic section names. The class is not a BFO material entity or process."@en ,',
        '                 "Физика как область исследования. Подклассы следуют библиотеке Physlib и носят академические имена разделов. Класс не является материальной сущностью или процессом BFO."@ru ;',
        '    phys:bfoReading "A field of inquiry about processes, qualities and regions of the physical world. The field itself is information about those entities, not one of them."@en ,',
        '                    "Область исследования о процессах, качествах и областях физического мира. Сама область — сведения об этих сущностях, а не одна из них."@ru ;',
        '    rdfs:seeAlso <http://purl.obolibrary.org/obo/BFO_0000015> .',
        "",
    ]
    for path in sorted(rows):
        row = rows[path]
        cid = class_id(path)
        bfo_en, bfo_ru = BFO[row["bfo"]]
        comment_en = row["gloss_en"] + " Academic section: " + row["sug_en"] + "."
        comment_ru = row["gloss_ru"] + " Академический раздел: " + row["sug_ru"] + "."
        aliases = [path.split("/")[-1]] + ALIASES.get(path, [])
        alias_lines = "\n".join(f'    phys:possibleAlias "{esc(alias)}" ;' for alias in aliases)
        lines += [
            f"###  {PHYS_NS}{cid}",
            f"phys:{cid} rdf:type owl:Class ;",
            f"    rdfs:subClassOf {parent_class(path)} ;",
            f'    <http://purl.org/dc/elements/1.1/creator> "{CREATOR}" ;',
            f'    <http://purl.org/dc/elements/1.1/date> "{DATE}"^^xsd:dateTime ;',
            f'    rdfs:label "{esc(row["en"])}"@en ,',
            f'               "{esc(row["ru"])}"@ru ;',
            f'    rdfs:comment "{esc(comment_en)}"@en ,',
            f'                 "{esc(comment_ru)}"@ru ;',
            f'    phys:physlibPath "{esc(path)}" ;',
            f'    phys:physlibFolderName "{esc(path.split("/")[-1])}" ;',
            f'    phys:suggestedParentConceptEn "{esc(row["sug_en"])}" ;',
            f'    phys:suggestedParentConceptRu "{esc(row["sug_ru"])}" ;',
            alias_lines,
            f'    phys:bfoReading "{esc(bfo_en)}"@en ,',
            f'                    "{esc(bfo_ru)}"@ru .',
            "",
        ]
    lines += [
        "phys:Physics owl:disjointWith phys:Mathematics .",
        "phys:Physics owl:disjointWith phys:Meta .",
        "phys:Mathematics owl:disjointWith phys:Meta .",
        "",
        "phys:Mathematics rdfs:seeAlso math:Math .",
        "",
    ]
    (destination / "scilib_phys_101.ttl").write_text("\n".join(lines), encoding="utf-8")
    catalog(destination / "catalog-v001.xml", [
        ("https://scilib.ai/ontology/interpretation/1.0.0",
         "../../../v_1_0_0/interpretation/scilib_interpretation_100.ttl"),
    ])


def catalog(path: Path, pairs: list[tuple[str, str]]) -> None:
    body = "\n".join(
        f'    <uri name="{name}" uri="{uri}"/>' for name, uri in pairs
    )
    path.write_text(
        '<?xml version="1.0" encoding="UTF-8" standalone="no"?>\n'
        '<catalog prefer="public" xmlns="urn:oasis:names:tc:entity:xmlns:xml:catalog">\n'
        f"{body}\n"
        "</catalog>\n",
        encoding="utf-8",
    )


def emit_bridge() -> None:
    destination = OUT / "bridge"
    destination.mkdir(parents=True, exist_ok=True)
    text = (ROOT / "v_1_0_0" / "bridge" / "scilib_bridge_100.ttl").read_text(encoding="utf-8")
    text = text.replace(
        "@prefix math: <https://scilib.ai/ontology/interpretation/math#> .",
        "@prefix phys: <https://scilib.ai/ontology/interpretation/phys#> .\n"
        "@prefix math: <https://scilib.ai/ontology/interpretation/math#> .",
    )
    text = text.replace(
        "owl:versionIRI <https://scilib.ai/ontology/bridge/1.0.0> ;",
        "owl:versionIRI <https://scilib.ai/ontology/bridge/1.0.1> ;",
    )
    text = text.replace(
        '<https://scilib.ai/ontology/interpretation/math/1.0.0>, <https://scilib.ai/ontology/representation/1.0.0> ,',
        '<https://scilib.ai/ontology/interpretation/math/1.0.0> ,\n'
        '    <https://scilib.ai/ontology/interpretation/phys/1.0.1> ,\n'
        '    <https://scilib.ai/ontology/representation/1.0.0> ,',
    )
    text = text.replace('owl:versionInfo "1.0.0" .', 'owl:versionInfo "1.0.1" .')
    text = text.replace(
        "math:Math rdfs:subClassOf interp:Domain .",
        "math:Math rdfs:subClassOf interp:Domain .\n\nphys:Physics rdfs:subClassOf interp:Domain .",
    )
    (destination / "scilib_bridge_101.ttl").write_text(text, encoding="utf-8")
    catalog(destination / "catalog-v001.xml", [
        ("https://scilib.ai/ontology/core/1.0.0", "../../v_1_0_0/core/scilib_core_100.ttl"),
        ("https://scilib.ai/ontology/interpretation/1.0.0", "../../v_1_0_0/interpretation/scilib_interpretation_100.ttl"),
        ("https://scilib.ai/ontology/interpretation/math/1.0.0", "../../v_1_0_0/interpretation/math/scilib_math_100.ttl"),
        ("https://scilib.ai/ontology/interpretation/phys/1.0.1", "../interpretation/phys/scilib_phys_101.ttl"),
        ("https://scilib.ai/ontology/representation/1.0.0", "../../v_1_0_0/representation/scilib_representation_100.ttl"),
        ("https://scilib.ai/ontology/resource/1.0.0", "../../v_1_0_0/resource/scilib_resource_100.ttl"),
    ])


def emit_full() -> None:
    destination = OUT / "full"
    destination.mkdir(parents=True, exist_ok=True)
    text = """@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@base <https://scilib.ai/ontology/full#> .

<https://scilib.ai/ontology/full> rdf:type owl:Ontology ;
    owl:versionIRI <https://scilib.ai/ontology/full/1.0.1> ;
    owl:imports <https://scilib.ai/ontology/bridge/1.0.1> ;
    dcterms:created "2025-12-16"^^xsd:date ;
    dcterms:license <https://creativecommons.org/licenses/by/4.0/> ;
    dcterms:publisher "SciLib.ai" ;
    rdfs:label "SciLib Full Ontology"@en ,
               "Центральный модуль онтологии SciLib"@ru ;
    rdfs:comment "Full module for release 1.0.1. Imports Bridge 1.0.1, which imports Core, Interpretation, Math, Physics, Representation and Resource. No classes are declared here. The physics module adds the Physlib domain taxonomy; it does not load the Physlib dependency graph."@en ,
                 "Центральный модуль релиза 1.0.1. Импортирует мост 1.0.1, который импортирует ядро, интерпретацию, математику, физику, репрезентацию и ресурсы. Классы здесь не объявляются. Модуль физики добавляет таксономию доменов Physlib и не загружает граф зависимостей Physlib."@ru ;
    owl:versionInfo "1.0.1" .
"""
    (destination / "scilib_full_101.ttl").write_text(text, encoding="utf-8")
    catalog(destination / "catalog-v001.xml", [
        ("https://scilib.ai/ontology/bridge/1.0.1", "../bridge/scilib_bridge_101.ttl"),
    ])


MODULES_100 = [
    ROOT / "v_1_0_0/core/scilib_core_100.ttl",
    ROOT / "v_1_0_0/interpretation/scilib_interpretation_100.ttl",
    ROOT / "v_1_0_0/interpretation/math/scilib_math_100.ttl",
    ROOT / "v_1_0_0/representation/scilib_representation_100.ttl",
    ROOT / "v_1_0_0/resource/scilib_resource_100.ttl",
    ROOT / "v_1_0_0/bridge/scilib_bridge_100.ttl",
    ROOT / "v_1_0_0/full/scilib_full_100.ttl",
]


def merge(files: list[Path], ontology_iri: str, destination: Path, comment_en: str, comment_ru: str) -> int:
    graph = Graph()
    for path in files:
        graph.parse(path, format="turtle")
    graph.remove((None, OWL.imports, None))
    for ontology in list(graph.subjects(RDF.type, OWL.Ontology)):
        graph.remove((ontology, None, None))
    merged = URIRef(ontology_iri)
    graph.add((merged, RDF.type, OWL.Ontology))
    graph.add((merged, OWL.versionIRI, URIRef(ontology_iri)))
    graph.add((merged, OWL.versionInfo, Literal("1.0.1" if ontology_iri.endswith("1.0.1") else "1.0.0")))
    graph.add((merged, RDFS.label, Literal("SciLib merged ontology", lang="en")))
    graph.add((merged, RDFS.label, Literal("Слитая онтология SciLib", lang="ru")))
    graph.add((merged, RDFS.comment, Literal(comment_en, lang="en")))
    graph.add((merged, RDFS.comment, Literal(comment_ru, lang="ru")))
    destination.parent.mkdir(parents=True, exist_ok=True)
    graph.serialize(destination, format="turtle")
    return sum(1 for _ in graph.subjects(RDF.type, OWL.Class))


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    rows = build_rows()
    emit_phys(rows)
    emit_bridge()
    emit_full()
    modules_101 = [
        *MODULES_100[:5],
        OUT / "interpretation/phys/scilib_phys_101.ttl",
        OUT / "bridge/scilib_bridge_101.ttl",
        OUT / "full/scilib_full_101.ttl",
    ]
    n101 = merge(
        modules_101,
        "https://scilib.ai/ontology/merged/1.0.1",
        OUT / "merged" / "scilib_merged_101.ttl",
        "Flattened SciLib 1.0.1. Imports are inlined. The Physlib declaration graph is not part of this file.",
        "Плоская SciLib 1.0.1. Импорты встроены. Граф объявлений Physlib в этот файл не входит.",
    )
    print(f"physics classes {len(rows)} plus Physics root")
    print(f"merged 1.0.1 classes {n101}")


if __name__ == "__main__":
    load_rows()
    main()
