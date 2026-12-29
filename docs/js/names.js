// CMS files hospital names in capitals, and the Census adds the kind of place to a town's name. This tidies both.

const KEEP = new Set(("AD AHC AHN AHS AMG ARH AU BHMC BMH BSA CCF CCH CHI CMH CPMC DCH ECU FMC FSCC HCA HSC HSHS IHS II III IU IV JFK JPS KFH KU LBJ LDS LLC LLP LP LSU LTAC MCHS MFH MUSC NEA NGMC NYC NYU OKC OSF OU PAM PHI PIH PMC " +
  "RMC SCL SGHS SGMC SMC SSM STHS TGH TMC UAB UAMS UC UCF UCHEALTH UCI UCLA UCM UCSD UCSF UF UH UI UK UM UMC UMMC UNC UNM UPMC US USA USC USMD UT UTMB UVA UW VA " +
  "VCU VHC WVU AL AM AP AUM BCC BHS BSW CAH CCM CGH CHS CHWC CJW CMHA DRH ER FHN FS FW GHS HMH IH KPC LAC LCMC LLLP LR LSL MC MCN MCV MD MF MH NE NKC NLR NW OC OK OP OSS OSU PH PHD PHS " +
  "PSN RHG RMH SBH SE SEH SHMC SMDC SOM STL SW SWWI TCHD THS TJ TLC UHS UR USD VB WC WCA WMC WRMC WVUHS WW YK AZ FL IL KS MI MS NH NY PA SC TN TX VT WI").split(" "));
const SMALL = new Set(["and", "at", "de", "del", "for", "in", "of", "on", "the"]);
const SPELLED = ("AdventHealth AllianceHealth AtlantiCare BayCare BronxCare CarePlex CarePoint CentraCare CommonSpirit CoxHealth DeKalb " +
  "DePaul DeQuincy DeSoto DeTar DeWitt DuBois DuPage FirstHealth HealthAlliance HealthEast HealthONE HealthSource HonorHealth " +
  "InterHealth LaFollette LaSalle LeBonheur LewisGale LifeBridge MacNeal MaineHealth MarinHealth MedCentral MedStar MemorialCare " +
  "MercyOne MetroHealth MultiCare MyMichigan NorthBay NorthCrest OhioHealth OrthoColorado PeaceHealth ProHealth ProMedica " +
  "RWJBarnabas SolutionHealth ThedaCare TidalHealth TriStar TrustPoint UCHealth UnityPoint WakeMed WellSpan dba fka").split(" ");
const SPECIAL = { ...Object.fromEntries(SPELLED.map((name) => [name.toLowerCase(), name])),
  oconnor: "O'Connor", obleness: "O'Bleness", stlukes: "St. Lukes" };

// "Dothan city" becomes "Dothan". Townships keep the word, because a city nearby often has the same name.
const KIND = /(?: (?:city and borough|city|town|village|borough|municipality|corporation|urban county|(?:consolidated|metropolitan|unified) government))?(?: \(balance\))?$/;
export const townName = (name) => name.replace(KIND, "");

export function ordinaryCase(name) {
  if (!name || name !== name.toUpperCase()) return name ?? "";
  let first = true;
  return name.replace(/\s+/g, " ").trim().replace(/- | -/g, " - ").replace(/ {2,}/g, " ").replace(/[A-Z0-9][A-Z0-9'’]*/g, (word) => {
    const low = word.toLowerCase(), start = first;
    first = false;
    if (KEEP.has(word)) return word;
    if (SPECIAL[low]) return SPECIAL[low];
    if (!start && SMALL.has(low)) return low;
    return low.replace(/^[a-z]/, (c) => c.toUpperCase()).replace(/^(O['’]|D['’]|Mc)([a-z])(?=[a-z])/, (_, a, b) => a + b.toUpperCase());
  });
}
