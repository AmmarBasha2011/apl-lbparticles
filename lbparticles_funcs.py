"""مولّد تلقائياً — مكتبة lbparticles لـ APL.

مكتبة lbparticles للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lbparticles، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LBPARTICLES_FUNCS = {
    "لبارتيكليس_بارتيكل_بارتيكل": "lbparticles.particle.Particle",
    "لبارتيكليس_بارتيكل_بارتيكل_ت": "lbparticles.particle.Particle.t",
    "لبارتيكليس_بارتيكل_بارتيكل_تشي_جيفين_تبيري": "lbparticles.particle.Particle.chi_given_tperi",
    "لبارتيكليس_بارتيكل_بارتيكل_تشي_يكسيس_جيفين_تبيري": "lbparticles.particle.Particle.chi_excess_given_tperi",
    "لبارتيكليس_بارتيكل_بارتيكل_جلب_R": "lbparticles.particle.Particle.getR",
    "لبارتيكليس_بارتيكل_بارتيكل_جيتبارت": "lbparticles.particle.Particle.getpart",
    "لبارتيكليس_بارتيكل_بارتيكل_ر_جيفين_تشي": "lbparticles.particle.Particle.r_given_chi",
    "لبارتيكليس_بارتيكل_بارتيكل_رفي": "lbparticles.particle.Particle.rphi",
    "لبارتيكليس_بارتيكل_بارتيكل_رفيكتوريزيد": "lbparticles.particle.Particle.rvectorized",
    "لبارتيكليس_بارتيكل_بارتيكل_زفاس_جيفين_تبيري": "lbparticles.particle.Particle.zphase_given_tperi",
    "لبارتيكليس_بارتيكل_بارتيكل_زفز": "lbparticles.particle.Particle.zvz",
    "لبارتيكليس_بارتيكل_بارتيكل_زفز_فاورير": "lbparticles.particle.Particle.zvz_fourier",
    "لبارتيكليس_بارتيكل_بارتيكل_زفز_فلوكويت": "lbparticles.particle.Particle.zvz_floquet",
    "لبارتيكليس_بارتيكل_بارتيكل_فابس": "lbparticles.particle.Particle.vabs",
    "لبارتيكليس_بارتيكل_بارتيكل_في": "lbparticles.particle.Particle.phi",
    "لبارتيكليس_بارتيكل_بارتيكل_كسابس": "lbparticles.particle.Particle.xabs",
    "لبارتيكليس_بارتيكل_بارتيكل_كسريل_جزء": "lbparticles.particle.Particle.xrelPart",
    "لبارتيكليس_بارتيكل_بارتيكل_كسفابس": "lbparticles.particle.Particle.xvabs",
    "لبارتيكليس_بارتيكل_بارتيكل_كسفينكلينيد": "lbparticles.particle.Particle.xvinclined",
    "لبارتيكليس_بارتيكل_بارتيكل_نو": "lbparticles.particle.Particle.nu",
    "لبارتيكليس_بارتيكل_بارتيكل_نورب": "lbparticles.particle.Particle.Norb",
    "لبارتيكليس_بارتيكل_بارتيكل_و_جيفين_تشي": "lbparticles.particle.Particle.u_given_chi",
    "لبارتيكليس_بارتيكل_بارتيكل_وفوينكلينيد": "lbparticles.particle.Particle.uvwinclined",
    "لبارتيكليس_بارتيكل_بارتيكل_يتا_جيفين_تشي": "lbparticles.particle.Particle.eta_given_chi",
    "لبارتيكليس_بارتيكل_بارتيكل_يس": "lbparticles.particle.Particle.ess",
    "لبارتيكليس_بارتيكل_بارتيكل_يسق": "lbparticles.particle.Particle.essq",
    "لبارتيكليس_بارتيكل_بارتيكل_يفسين": "lbparticles.particle.Particle.effsin",
    "لبارتيكليس_بارتيكل_بارتيكل_يفكوس": "lbparticles.particle.Particle.effcos",
    "لبارتيكليس_بارتيكل_بارتيكل_يمفي": "lbparticles.particle.Particle.emphi",
    "لبارتيكليس_بارتيكل_بارتيكل_ينيتياليز_ز_فاورير": "lbparticles.particle.Particle.initialize_z_fourier",
    "لبارتيكليس_بارتيكل_بارتيكل_ينيتياليز_ز_نوميريكال": "lbparticles.particle.Particle.initialize_z_numerical",
    "لبارتيكليس_بارتيكل_بيسيويس_بارتيكل_غلاف": "lbparticles.particle.PiecewiseParticleWrapper",
    "لبارتيكليس_بارتيكل_بيسيويس_بارتيكل_غلاف_أضف": "lbparticles.particle.PiecewiseParticleWrapper.add",
    "لبارتيكليس_بارتيكل_بيسيويس_بارتيكل_غلاف_جيتبارت": "lbparticles.particle.PiecewiseParticleWrapper.getpart",
    "لبارتيكليس_بارتيكل_بيسيويس_بارتيكل_غلاف_كسابس": "lbparticles.particle.PiecewiseParticleWrapper.xabs",
    "لبارتيكليس_بارتيكل_بيسيويس_بارتيكل_غلاف_كسفابس": "lbparticles.particle.PiecewiseParticleWrapper.xvabs",
    "لبارتيكليس_بارتيكل_بيسيويس_بارتيكل_غلاف_يكسيستس": "lbparticles.particle.PiecewiseParticleWrapper.exists",
    "لبارتيكليس_بريكومبوتير_بريكومبوتير": "lbparticles.precomputer.Precomputer",
    "لبارتيكليس_بريكومبوتير_بريكومبوتير_بريكومبوت_ينفيرسيس_وب_إلى": "lbparticles.precomputer.Precomputer.precompute_inverses_up_to",
    "لبارتيكليس_بريكومبوتير_بريكومبوتير_جلب_ت_تيرمس": "lbparticles.precomputer.Precomputer.get_t_terms",
    "لبارتيكليس_بريكومبوتير_بريكومبوتير_جلب_تشي_ار": "lbparticles.precomputer.Precomputer.get_chi_arr",
    "لبارتيكليس_بريكومبوتير_بريكومبوتير_جلب_تشي_فهرس_ار": "lbparticles.precomputer.Precomputer.get_chi_index_arr",
    "لبارتيكليس_بريكومبوتير_بريكومبوتير_حمّل": "lbparticles.precomputer.Precomputer.load",
    "لبارتيكليس_بريكومبوتير_بريكومبوتير_ساف": "lbparticles.precomputer.Precomputer.save",
    "لبارتيكليس_بريكومبوتير_بريكومبوتير_ينفيرت": "lbparticles.precomputer.Precomputer.invert",
    "لبارتيكليس_بريكومبوتير_كومبوت_تارجيت_بيانات": "lbparticles.precomputer.compute_target_data",
    "لبارتيكليس_بريكومبوتير_يفالوات_ينتيجرالس": "lbparticles.precomputer.evaluate_integrals",
    "لبارتيكليس_بوتينتيالس_بوتينتيال": "lbparticles.potentials.Potential",
    "لبارتيكليس_بوتينتيالس_بوتينتيال_اسم": "lbparticles.potentials.Potential.name",
    "لبارتيكليس_بوتينتيالس_بوتينتيال_در": "lbparticles.potentials.Potential.ddr",
    "لبارتيكليس_بوتينتيالس_بوتينتيال_در_2": "lbparticles.potentials.Potential.ddr2",
    "لبارتيكليس_بوتينتيالس_بوتينتيال_غلاف": "lbparticles.potentials.PotentialWrapper",
    "لبارتيكليس_بوتينتيالس_بوتينتيال_غلاف_اسم": "lbparticles.potentials.PotentialWrapper.name",
    "لبارتيكليس_بوتينتيالس_بوتينتيال_غلاف_جاما": "lbparticles.potentials.PotentialWrapper.gamma",
    "لبارتيكليس_بوتينتيالس_بوتينتيال_غلاف_در": "lbparticles.potentials.PotentialWrapper.ddr",
    "لبارتيكليس_بوتينتيالس_بوتينتيال_غلاف_در_2": "lbparticles.potentials.PotentialWrapper.ddr2",
    "لبارتيكليس_بوتينتيالس_بوتينتيال_غلاف_فك": "lbparticles.potentials.PotentialWrapper.vc",
    "لبارتيكليس_بوتينتيالس_بوتينتيال_غلاف_كابا": "lbparticles.potentials.PotentialWrapper.kappa",
    "لبارتيكليس_بوتينتيالس_بوتينتيال_غلاف_نو": "lbparticles.potentials.PotentialWrapper.nu",
    "لبارتيكليس_بوتينتيالس_بوتينتيال_غلاف_وميجا": "lbparticles.potentials.PotentialWrapper.Omega",
    "لبارتيكليس_بوتينتيالس_بوتينتيال_غلاف_ينيتياليز_ديلتابسي": "lbparticles.potentials.PotentialWrapper.initialize_deltapsi",
    "لبارتيكليس_بوتينتيالس_جالبي_بوتينتيال": "lbparticles.potentials.galpyPotential",
    "لبارتيكليس_بوتينتيالس_جالبي_بوتينتيال_اسم": "lbparticles.potentials.galpyPotential.name",
    "لبارتيكليس_بوتينتيالس_جالبي_بوتينتيال_در": "lbparticles.potentials.galpyPotential.ddr",
    "لبارتيكليس_بوتينتيالس_جالبي_بوتينتيال_در_2": "lbparticles.potentials.galpyPotential.ddr2",
    "لبارتيكليس_بوتينتيالس_جالبي_فريق": "lbparticles.potentials.galpyFreq",
    "لبارتيكليس_بوتينتيالس_سجل_بوتينتيال": "lbparticles.potentials.LogPotential",
    "لبارتيكليس_بوتينتيالس_سجل_بوتينتيال_اسم": "lbparticles.potentials.LogPotential.name",
    "لبارتيكليس_بوتينتيالس_سجل_بوتينتيال_در": "lbparticles.potentials.LogPotential.ddr",
    "لبارتيكليس_بوتينتيالس_سجل_بوتينتيال_در_2": "lbparticles.potentials.LogPotential.ddr2",
    "لبارتيكليس_بوتينتيالس_نوميريكال_فريق_ديريف": "lbparticles.potentials.numericalFreqDeriv",
    "لبارتيكليس_بوتينتيالس_هيرنكويست_بوتينتيال": "lbparticles.potentials.HernquistPotential",
    "لبارتيكليس_بوتينتيالس_هيرنكويست_بوتينتيال_اسم": "lbparticles.potentials.HernquistPotential.name",
    "لبارتيكليس_بوتينتيالس_هيرنكويست_بوتينتيال_در": "lbparticles.potentials.HernquistPotential.ddr",
    "لبارتيكليس_بوتينتيالس_هيرنكويست_بوتينتيال_در_2": "lbparticles.potentials.HernquistPotential.ddr2",
    "لبارتيكليس_بوتينتيالس_هيرنكويست_بوتينتيال_فسيرك": "lbparticles.potentials.HernquistPotential.vcirc",
    "لبارتيكليس_بوتينتيالس_هيرنكويست_بوتينتيال_ماس": "lbparticles.potentials.HernquistPotential.mass",
    "لبارتيكليس_وتيل_سيليند_فيك": "lbparticles.util.CylindVec",
    "لبارتيكليس_وتيل_سيليند_فيك_سيليند_إلى_كارت": "lbparticles.util.CylindVec.cylind_to_cart",
    "لبارتيكليس_وتيل_فيرت_خيار_ينوم": "lbparticles.util.VertOptionEnum",
    "لبارتيكليس_وتيل_كارت_فيك": "lbparticles.util.CartVec",
    "لبارتيكليس_وتيل_كارت_فيك_كارت_إلى_سيليند": "lbparticles.util.CartVec.cart_to_cylind",
    "لبارتيكليس_وتيل_كوس_زيروس": "lbparticles.util.cos_zeros",
}

LBPARTICLES_CONSTS = {
}

IMPORT_MODULES = ['lbparticles', 'lbparticles.particle', 'lbparticles.potentials', 'lbparticles.precomputer', 'lbparticles.util']
IMPORT_CHECK = r"(?<![\w.])(?:lbparticles)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LBPARTICLES_HELP = [
    "# lbparticles - مكتبة lbparticles للغة APL",
]

_LBPARTICLES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lbparticles_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LBPARTICLES_CONSTS:
        return LBPARTICLES_CONSTS[word]
    if word in LBPARTICLES_FUNCS:
        return LBPARTICLES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LBPARTICLES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LBPARTICLES_TOKEN.sub(_lbparticles_replace, text)
