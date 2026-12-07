"""مولّد تلقائياً — مكتبة diwcalcmc_pkg لـ APL.

مكتبة dIWCalcMC_pkg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dIWCalcMC_pkg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIWCALCMC_PKG_FUNCS = {
    "د_IW_كالك_MC_بكج_O_نيل_HP_IW_O_نيل_HP": "dIWCalcMC_pkg.ONeillHP.IW_ONeill_HP",
    "د_IW_كالك_MC_بكج_O_نيل_HP_إجمالي_بريسور": "dIWCalcMC_pkg.ONeillHP.total_pressure",
    "د_IW_كالك_MC_بكج_O_نيل_HP_بريسور_فينيت": "dIWCalcMC_pkg.ONeillHP.pressure_vinet",
    "د_IW_كالك_MC_بكج_O_نيل_HP_بيرتش_مورناغان_بريسور": "dIWCalcMC_pkg.ONeillHP.birch_murnaghan_pressure",
    "د_IW_كالك_MC_بكج_O_نيل_HP_ثيرمال_فري_ينيرجي": "dIWCalcMC_pkg.ONeillHP.thermal_free_energy",
    "د_IW_كالك_MC_بكج_O_نيل_HP_ثيرمال_ينيرجي": "dIWCalcMC_pkg.ONeillHP.thermal_energy",
    "د_IW_كالك_MC_بكج_O_نيل_HP_جد_ريدوسيد_فولوم": "dIWCalcMC_pkg.ONeillHP.find_reduced_volume",
    "د_IW_كالك_MC_بكج_O_نيل_HP_جيبس_ينيرجي_فاس": "dIWCalcMC_pkg.ONeillHP.gibbs_energy_phase",
    "د_IW_كالك_MC_بكج_O_نيل_HP_ساف_روت": "dIWCalcMC_pkg.ONeillHP.safe_root",
    "د_IW_كالك_MC_بكج_O_نيل_HP_فدب_ينتيجرال": "dIWCalcMC_pkg.ONeillHP.vdp_integral",
    "د_IW_كالك_MC_بكج_O_نيل_HP_في_فاس_ترانسيتيونس": "dIWCalcMC_pkg.ONeillHP.fe_phase_transitions",
    "د_IW_كالك_MC_بكج_O_نيل_HP_كومبوت_د_G_مي_BM": "dIWCalcMC_pkg.ONeillHP.compute_dG_MieBM",
    "د_IW_كالك_MC_بكج_O_نيل_HP_ينتيجرات_بريسور": "dIWCalcMC_pkg.ONeillHP.integrate_pressure",
    "د_IW_كالك_MC_بكج_O_نيل_HP_ينتيجرال_فد_P": "dIWCalcMC_pkg.ONeillHP.integral_VdP",
    "د_IW_كالك_MC_بكج_ا_سي_تيرم_اكتيفيتي": "dIWCalcMC_pkg.aSi.term_activity",
    "د_IW_كالك_MC_بكج_ا_سي_شغّل_ميتال_اكتيفيتي_موديلس": "dIWCalcMC_pkg.aSi.run_metal_activity_models",
    "د_IW_كالك_MC_بكج_ا_سي_كالك_ميتال_اكتيفيتيس": "dIWCalcMC_pkg.aSi.calc_metal_activities",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_H_ناقص_H298": "dIWCalcMC_pkg.SiSiO2HP.H_minus_H298",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_S_ابسولوت": "dIWCalcMC_pkg.SiSiO2HP.S_absolute",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_V_من_P_T": "dIWCalcMC_pkg.SiSiO2HP.V_of_P_T",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_براكيت": "dIWCalcMC_pkg.SiSiO2HP.bracket",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_بريسور": "dIWCalcMC_pkg.SiSiO2HP.pressure",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_جيبس": "dIWCalcMC_pkg.SiSiO2HP.Gibbs",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_جيبس_فري_ينيرجي": "dIWCalcMC_pkg.SiSiO2HP.gibbs_free_energy",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_جيبس_فري_ينيرجي_موديل_2_ليكويد": "dIWCalcMC_pkg.SiSiO2HP.gibbs_free_energy_model_2_liquid",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_ف_O_2_سي_سي_O_2": "dIWCalcMC_pkg.SiSiO2HP.fO2_SiSiO2",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_فولوم": "dIWCalcMC_pkg.SiSiO2HP.volume",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_فينيت": "dIWCalcMC_pkg.SiSiO2HP.Vinet",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_فينيت_ثيرمال_فولوم": "dIWCalcMC_pkg.SiSiO2HP.VinetThermalVolume",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_هيلمهولتز_فري_ينيرجي": "dIWCalcMC_pkg.SiSiO2HP.helmholtz_free_energy",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_ينتيجرات_V_د_P": "dIWCalcMC_pkg.SiSiO2HP.integrate_V_dP",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_HP_ينتيجرال_V_فس_P": "dIWCalcMC_pkg.SiSiO2HP.integral_V_vs_P",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_G_سي_HP_فاست": "dIWCalcMC_pkg.SiSiO2solidHP.GSiHP_fast",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_G_سي_O_2_HP": "dIWCalcMC_pkg.SiSiO2solidHP.GSiO2_HP",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_H_ناقص_H298": "dIWCalcMC_pkg.SiSiO2solidHP.H_minus_H298",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_S_ابسولوت": "dIWCalcMC_pkg.SiSiO2solidHP.S_absolute",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_V_P_ثيرمال_فاست": "dIWCalcMC_pkg.SiSiO2solidHP.V_P_thermal_fast",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_امسح_بريكومبوتيد_تابليس": "dIWCalcMC_pkg.SiSiO2solidHP.clear_precomputed_tables",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_بريكومبوت_PV_تابل": "dIWCalcMC_pkg.SiSiO2solidHP.precompute_PV_table",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_بريكومبوت_كل_PV_تابليس": "dIWCalcMC_pkg.SiSiO2solidHP.precompute_all_PV_tables",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_تيوسث": "dIWCalcMC_pkg.SiSiO2solidHP.teosth",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_جيبس_NIST": "dIWCalcMC_pkg.SiSiO2solidHP.GibbsNIST",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_جيبس_سي_I": "dIWCalcMC_pkg.SiSiO2solidHP.GibbsSi_I",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_جيبس_سي_O_2_ماو": "dIWCalcMC_pkg.SiSiO2solidHP.Gibbs_SiO2_Mao",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_جيبس_سي_O_2_هولاند": "dIWCalcMC_pkg.SiSiO2solidHP.Gibbs_SiO2_Holland",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_جيبس_سيكالفاد": "dIWCalcMC_pkg.SiSiO2solidHP.GibbsSicalphad",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_جيبس_ينتيجرال_فاس_فاست": "dIWCalcMC_pkg.SiSiO2solidHP.Gibbs_integral_phase_fast",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_ريبويلد_كل_تابليس": "dIWCalcMC_pkg.SiSiO2solidHP.rebuild_all_tables",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_سجل_10_فو_2": "dIWCalcMC_pkg.SiSiO2solidHP.log10fo2",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_ف_O_2_سي_سي_O_2_سوليد_HP": "dIWCalcMC_pkg.SiSiO2solidHP.fO2_SiSiO2solidHP",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_ف_فينيت": "dIWCalcMC_pkg.SiSiO2solidHP.f_Vinet",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_فينيت_ثيرمال_فولوم": "dIWCalcMC_pkg.SiSiO2solidHP.VinetThermalVolume",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_قزكويترانس_سيمبليفيد": "dIWCalcMC_pkg.SiSiO2solidHP.qzcoetrans_simplified",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_كالكولات_G_فاس": "dIWCalcMC_pkg.SiSiO2solidHP.calculate_G_phase",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_كريستوكوارتزترانس_سيمبليفيد": "dIWCalcMC_pkg.SiSiO2solidHP.cristoquartztrans_simplified",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_كويستيشترانس_سيمبليفيد": "dIWCalcMC_pkg.SiSiO2solidHP.coestishtrans_simplified",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_لانداوهب_1_بار": "dIWCalcMC_pkg.SiSiO2solidHP.landauhp1bar",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_ينتيجرال_كب_T_كالفاد": "dIWCalcMC_pkg.SiSiO2solidHP.integral_CpT_Calphad",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_ينتيجرال_كب_T_ماو": "dIWCalcMC_pkg.SiSiO2solidHP.integral_CpT_Mao",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_ينتيجرال_كب_T_هولاند": "dIWCalcMC_pkg.SiSiO2solidHP.integral_CpT_Holland",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_ينتيجرال_كب_كالفاد": "dIWCalcMC_pkg.SiSiO2solidHP.integral_Cp_Calphad",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_ينتيجرال_كب_ماو": "dIWCalcMC_pkg.SiSiO2solidHP.integral_Cp_Mao",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_ينتيجرال_كب_هولاند": "dIWCalcMC_pkg.SiSiO2solidHP.integral_Cp_Holland",
    "د_IW_كالك_MC_بكج_هيرستش_HP_IW_هيرستش_HP": "dIWCalcMC_pkg.HirschHP.IW_Hirsch_HP",
    "د_IW_كالك_MC_بكج_هيرستش_HP_جيبس_بولي": "dIWCalcMC_pkg.HirschHP.GibbsPoly",
    "د_IW_كالك_MC_بكج_هيرستش_HP_ستابل_يرون_فاس": "dIWCalcMC_pkg.HirschHP.StableIronPhase",
    "د_IW_كالك_MC_بكج_هيرستش_HP_فينيت_فولوم_فونك_2": "dIWCalcMC_pkg.HirschHP.VinetVolumeFunc2",
    "د_IW_كالك_MC_بكج_هيرستش_HP_نيوت_راف_زيرو": "dIWCalcMC_pkg.HirschHP.NewtRaphZero",
}

DIWCALCMC_PKG_CONSTS = {
    "د_IW_كالك_MC_بكج_ا_سي_R": "dIWCalcMC_pkg.aSi.R",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_ALPHA_PRIME": "dIWCalcMC_pkg.SiSiO2solidHP.ALPHA_PRIME",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_ALPHA_داوبل_PRIME": "dIWCalcMC_pkg.SiSiO2solidHP.ALPHA_DOUBLE_PRIME",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_C2": "dIWCalcMC_pkg.SiSiO2solidHP.C2",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_C5": "dIWCalcMC_pkg.SiSiO2solidHP.C5",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_EET1": "dIWCalcMC_pkg.SiSiO2solidHP.EET1",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_EET2": "dIWCalcMC_pkg.SiSiO2solidHP.EET2",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_THETA_E_PRIME": "dIWCalcMC_pkg.SiSiO2solidHP.THETA_E_PRIME",
    "د_IW_كالك_MC_بكج_سي_سي_O_2_سوليد_HP_THETA_E_داوبل_PRIME": "dIWCalcMC_pkg.SiSiO2solidHP.THETA_E_DOUBLE_PRIME",
}

IMPORT_MODULES = ['dIWCalcMC_pkg', 'dIWCalcMC_pkg.HirschHP', 'dIWCalcMC_pkg.ONeillHP', 'dIWCalcMC_pkg.SiSiO2HP', 'dIWCalcMC_pkg.SiSiO2solidHP', 'dIWCalcMC_pkg.aSi']
IMPORT_CHECK = r"(?<![\w.])(?:dIWCalcMC_pkg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIWCALCMC_PKG_HELP = [
    "# diwcalcmc_pkg - مكتبة dIWCalcMC_pkg للغة APL",
]

_DIWCALCMC_PKG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _diwcalcmc_pkg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIWCALCMC_PKG_CONSTS:
        return DIWCALCMC_PKG_CONSTS[word]
    if word in DIWCALCMC_PKG_FUNCS:
        return DIWCALCMC_PKG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIWCALCMC_PKG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIWCALCMC_PKG_TOKEN.sub(_diwcalcmc_pkg_replace, text)
