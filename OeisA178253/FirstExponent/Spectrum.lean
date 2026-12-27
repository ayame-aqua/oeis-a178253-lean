import OeisA178253.FirstExponent.FamilyFramework
namespace Spectrum
open FamilyFramework FactoredChecker
set_option maxRecDepth 1000000
set_option maxHeartbeats 0

def f2 : Family := ⟨2,3,18,1,1,2,5,1,0,1,3,5,15⟩
theorem valid2 : f2.valid := by decide
theorem check2 : check f2.seed f2.q f2.T₀ f2.B = true := by decide +kernel

def f3 : Family := ⟨3,3,22,1,1,3,10,1,0,1,3,8,30⟩
theorem valid3 : f3.valid := by decide
theorem check3 : check f3.seed f3.q f3.T₀ f3.B = true := by decide +kernel

def f4 : Family := ⟨4,4,30,2,1,4,17,2,0,2,4,14,68⟩
theorem valid4 : f4.valid := by decide
theorem check4 : check f4.seed f4.q f4.T₀ f4.B = true := by decide +kernel

def f5 : Family := ⟨5,5,35,2,1,5,26,2,0,2,5,23,130⟩
theorem valid5 : f5.valid := by decide
theorem check5 : check f5.seed f5.q f5.T₀ f5.B = true := by decide +kernel

def f6 : Family := ⟨6,7,40,2,1,6,37,2,0,2,7,40,259⟩
theorem valid6 : f6.valid := by decide
theorem check6 : check f6.seed f6.q f6.T₀ f6.B = true := by decide +kernel

def f7 : Family := ⟨7,9,45,2,1,7,50,2,0,2,9,61,450⟩
theorem valid7 : f7.valid := by decide
theorem check7 : check f7.seed f7.q f7.T₀ f7.B = true := by decide +kernel

def f8 : Family := ⟨8,9,58,3,1,8,65,3,0,3,9,69,585⟩
theorem valid8 : f8.valid := by decide
theorem check8 : check f8.seed f8.q f8.T₀ f8.B = true := by decide +kernel

def f9 : Family := ⟨9,11,64,3,1,9,82,3,0,3,11,96,902⟩
theorem valid9 : f9.valid := by decide
theorem check9 : check f9.seed f9.q f9.T₀ f9.B = true := by decide +kernel

def f10 : Family := ⟨10,13,70,3,1,10,101,3,0,3,13,127,1313⟩
theorem valid10 : f10.valid := by decide
theorem check10 : check f10.seed f10.q f10.T₀ f10.B = true := by decide +kernel

def f11 : Family := ⟨11,16,76,3,1,11,122,3,0,3,16,173,1952⟩
theorem valid11 : f11.valid := by decide
theorem check11 : check f11.seed f11.q f11.T₀ f11.B = true := by decide +kernel

def f12 : Family := ⟨12,17,82,3,1,12,145,3,0,3,17,201,2465⟩
theorem valid12 : f12.valid := by decide
theorem check12 : check f12.seed f12.q f12.T₀ f12.B = true := by decide +kernel

def f13 : Family := ⟨13,19,88,3,1,13,170,3,0,3,19,244,3230⟩
theorem valid13 : f13.valid := by decide
theorem check13 : check f13.seed f13.q f13.T₀ f13.B = true := by decide +kernel

def f14 : Family := ⟨14,22,94,3,1,14,197,3,0,3,22,305,4334⟩
theorem valid14 : f14.valid := by decide
theorem check14 : check f14.seed f14.q f14.T₀ f14.B = true := by decide +kernel

def f15 : Family := ⟨15,23,100,3,1,15,226,3,0,3,23,342,5198⟩
theorem valid15 : f15.valid := by decide
theorem check15 : check f15.seed f15.q f15.T₀ f15.B = true := by decide +kernel

def f16 : Family := ⟨16,23,122,4,1,16,257,4,0,4,23,364,5911⟩
theorem valid16 : f16.valid := by decide
theorem check16 : check f16.seed f16.q f16.T₀ f16.B = true := by decide +kernel

def f17 : Family := ⟨17,25,129,4,1,17,290,4,0,4,25,421,7250⟩
theorem valid17 : f17.valid := by decide
theorem check17 : check f17.seed f17.q f17.T₀ f17.B = true := by decide +native

def f18 : Family := ⟨18,27,136,4,1,18,325,4,0,4,27,482,8775⟩
theorem valid18 : f18.valid := by decide
theorem check18 : check f18.seed f18.q f18.T₀ f18.B = true := by decide +native

def f19 : Family := ⟨19,29,143,4,1,19,362,4,0,4,29,547,10498⟩
theorem valid19 : f19.valid := by decide
theorem check19 : check f19.seed f19.q f19.T₀ f19.B = true := by decide +native

def f20 : Family := ⟨20,31,150,4,1,20,401,4,0,4,31,616,12431⟩
theorem valid20 : f20.valid := by decide
theorem check20 : check f20.seed f20.q f20.T₀ f20.B = true := by decide +native

def f21 : Family := ⟨21,33,157,4,1,21,442,4,0,4,33,689,14586⟩
theorem valid21 : f21.valid := by decide
theorem check21 : check f21.seed f21.q f21.T₀ f21.B = true := by decide +native

def f22 : Family := ⟨22,35,164,4,1,22,485,4,0,4,35,766,16975⟩
theorem valid22 : f22.valid := by decide
theorem check22 : check f22.seed f22.q f22.T₀ f22.B = true := by decide +native

def f23 : Family := ⟨23,37,171,4,1,23,530,4,0,4,37,847,19610⟩
theorem valid23 : f23.valid := by decide
theorem check23 : check f23.seed f23.q f23.T₀ f23.B = true := by decide +native

def f24 : Family := ⟨24,38,82,0,1,25,625,0,0,0,38,950,23750⟩
theorem valid24 : f24.valid := by decide
theorem check24 : check f24.seed f24.q f24.T₀ f24.B = true := by decide +native

def f25 : Family := ⟨25,1002,1935,37,0,9,26,74,0,37,37,8981,26052⟩
theorem valid25 : f25.valid := by decide
theorem check25 : check f25.seed f25.q f25.T₀ f25.B = true := by decide +native

def f26 : Family := ⟨26,439,660,11,10,29,39,20,22,0,4399,12742,17110⟩
theorem valid26 : f26.valid := by decide
theorem check26 : check f26.seed f26.q f26.T₀ f26.B = true := by decide +native

def f27 : Family := ⟨27,342,577,9,29,44,87,0,0,18,9909,15039,29763⟩
theorem valid27 : f27.valid := by decide
theorem check27 : check f27.seed f27.q f27.T₀ f27.B = true := by decide +native

def f28 : Family := ⟨28,353,542,8,10,29,39,15,16,0,3537,10245,13759⟩
theorem valid28 : f28.valid := by decide
theorem check28 : check f28.seed f28.q f28.T₀ f28.B = true := by decide +native

def f29 : Family := ⟨29,278,474,7,44,74,103,13,13,0,12238,20578,28627⟩
theorem valid29 : f29.valid := by decide
theorem check29 : check f29.seed f29.q f29.T₀ f29.B = true := by decide +native

def f30 : Family := ⟨30,487,700,10,11,32,43,20,20,0,5367,15594,20931⟩
theorem valid30 : f30.valid := by decide
theorem check30 : check f30.seed f30.q f30.T₀ f30.B = true := by decide +native

def f31 : Family := ⟨31,173,289,3,146,209,250,0,5,6,25255,36159,43253⟩
theorem valid31 : f31.valid := by decide
theorem check31 : check f31.seed f31.q f31.T₀ f31.B = true := by decide +native

def f32 : Family := ⟨32,102,234,2,102,256,407,0,0,4,10402,26110,41516⟩
theorem valid32 : f32.valid := by decide
theorem check32 : check f32.seed f32.q f32.T₀ f32.B = true := by decide +native

def f33 : Family := ⟨33,401,604,8,59,74,103,15,0,0,23666,29666,41295⟩
theorem valid33 : f33.valid := by decide
theorem check33 : check f33.seed f33.q f33.T₀ f33.B = true := by decide +native

def f34 : Family := ⟨34,520,792,10,12,35,47,18,20,0,6248,18210,24430⟩
theorem valid34 : f34.valid := by decide
theorem check34 : check f34.seed f34.q f34.T₀ f34.B = true := by decide +native

def f35 : Family := ⟨35,857,990,1,1,35,36,1,0,25,857,29994,30876⟩
theorem valid35 : f35.valid := by decide
theorem check35 : check f35.seed f35.q f35.T₀ f35.B = true := by decide +native

def f36 : Family := ⟨36,493,766,9,13,38,51,16,18,0,6416,18743,25134⟩
theorem valid36 : f36.valid := by decide
theorem check36 : check f36.seed f36.q f36.T₀ f36.B = true := by decide +native

def f37 : Family := ⟨37,865,1046,0,1,34,35,0,0,25,865,29410,30300⟩
theorem valid37 : f37.valid := by decide
theorem check37 : check f37.seed f37.q f37.T₀ f37.B = true := by decide +native

def f38 : Family := ⟨38,892,1074,2,1,35,36,2,0,25,892,31218,32135⟩
theorem valid38 : f38.valid := by decide
theorem check38 : check f38.seed f38.q f38.T₀ f38.B = true := by decide +native

def f39 : Family := ⟨39,922,1102,8,1,35,36,8,0,25,922,32262,33209⟩
theorem valid39 : f39.valid := by decide
theorem check39 : check f39.seed f39.q f39.T₀ f39.B = true := by decide +native

def f40 : Family := ⟨40,917,1130,21,1,33,34,21,0,25,917,30240,31182⟩
theorem valid40 : f40.valid := by decide
theorem check40 : check f40.seed f40.q f40.T₀ f40.B = true := by decide +native

def f41 : Family := ⟨41,933,1158,12,1,34,35,12,0,25,933,31710,32668⟩
theorem valid41 : f41.valid := by decide
theorem check41 : check f41.seed f41.q f41.T₀ f41.B = true := by decide +native

def f42 : Family := ⟨42,927,1186,3,1,33,34,3,0,25,927,30588,31540⟩
theorem valid42 : f42.valid := by decide
theorem check42 : check f42.seed f42.q f42.T₀ f42.B = true := by decide +native

def f43 : Family := ⟨43,870,5471,0,1,35,36,0,99,124,870,30549,31444⟩
theorem valid43 : f43.valid := by decide
theorem check43 : check f43.seed f43.q f43.T₀ f43.B = true := by decide +native

def f44 : Family := ⟨44,635,17126,0,1,36,37,0,361,386,635,23221,23881⟩
theorem valid44 : f44.valid := by decide
theorem check44 : check f44.seed f44.q f44.T₀ f44.B = true := by decide +native

def f45 : Family := ⟨45,1019,4150,89,1,29,30,89,0,25,1019,29462,30506⟩
theorem valid45 : f45.valid := by decide
theorem check45 : check f45.seed f45.q f45.T₀ f45.B = true := by decide +native

def f46 : Family := ⟨46,706,3046,63,3,35,38,63,25,0,2118,24672,26765⟩
theorem valid46 : f46.valid := by decide
theorem check46 : check f46.seed f46.q f46.T₀ f46.B = true := by decide +native

def f47 : Family := ⟨47,845,1373,0,2,33,35,0,26,1,1690,27911,29576⟩
theorem valid47 : f47.valid := by decide
theorem check47 : check f47.seed f47.q f47.T₀ f47.B = true := by decide +native

def f48 : Family := ⟨48,869,11242,0,3,35,38,0,206,231,2607,30621,33253⟩
theorem valid48 : f48.valid := by decide
theorem check48 : check f48.seed f48.q f48.T₀ f48.B = true := by decide +native

def f49 : Family := ⟨49,724,8634,173,3,34,37,173,28,0,2172,24471,26615⟩
theorem valid49 : f49.valid := by decide
theorem check49 : check f49.seed f49.q f49.T₀ f49.B = true := by decide +native

def f50 : Family := ⟨50,1857,5460,0,7,15,22,0,81,106,12999,27936,40960⟩
theorem valid50 : f50.valid := by decide
theorem check50 : check f50.seed f50.q f50.T₀ f50.B = true := by decide +native

def f51 : Family := ⟨51,106,13780,0,127,448,655,51,183,267,13513,47671,69697⟩
theorem valid51 : f51.valid := by decide
theorem check51 : check f51.seed f51.q f51.T₀ f51.B = true := by decide +native

def f52 : Family := ⟨52,1007,1362,0,9,35,44,6,23,4,9069,35268,44312⟩
theorem valid52 : f52.valid := by decide
theorem check52 : check f52.seed f52.q f52.T₀ f52.B = true := by decide +native

def f53 : Family := ⟨53,122,21316,0,105,319,715,60,179,399,12870,39097,87629⟩
theorem valid53 : f53.valid := by decide
theorem check53 : check f53.seed f53.q f53.T₀ f53.B = true := by decide +native

def f54 : Family := ⟨54,841,2332,0,24,29,53,9,6,40,20193,24395,44613⟩
theorem valid54 : f54.valid := by decide
theorem check54 : check f54.seed f54.q f54.T₀ f54.B = true := by decide +native

def f55 : Family := ⟨55,114,21350,0,118,289,651,69,171,385,13521,33117,74599⟩
theorem valid55 : f55.valid := by decide
theorem check55 : check f55.seed f55.q f55.T₀ f55.B = true := by decide +native

/-- The degree-24 double-contact family has first odd weight at 56. -/
def f56 : Family := ⟨56,221,9000,0,64,183,493,20,53,149,14164,40496,109102⟩
theorem valid56 : f56.valid := by decide
theorem check56 : check f56.seed f56.q f56.T₀ f56.B = true := by decide +native

def families : List Family := [f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16,f17,f18,f19,f20,f21,f22,f23,f24,f25,f26,f27,f28,f29,f30,f31,f32,f33,f34,f35,f36,f37,f38,f39,f40,f41,f42,f43,f44,f45,f46,f47,f48,f49,f50,f51,f52,f53,f54,f55,f56]
theorem spectrum (q : Nat) (h1 : 2 ≤ q) (h2 : q ≤ 56) :
    ∃ f : Family, f.q = q ∧ f.valid ∧ check f.seed f.q f.T₀ f.B = true := by
  have h : q = 2 ∨ q = 3 ∨ q = 4 ∨ q = 5 ∨ q = 6 ∨ q = 7 ∨ q = 8 ∨ q = 9 ∨ q = 10 ∨ q = 11 ∨ q = 12 ∨ q = 13 ∨ q = 14 ∨ q = 15 ∨ q = 16 ∨ q = 17 ∨ q = 18 ∨ q = 19 ∨ q = 20 ∨ q = 21 ∨ q = 22 ∨ q = 23 ∨ q = 24 ∨ q = 25 ∨ q = 26 ∨ q = 27 ∨ q = 28 ∨ q = 29 ∨ q = 30 ∨ q = 31 ∨ q = 32 ∨ q = 33 ∨ q = 34 ∨ q = 35 ∨ q = 36 ∨ q = 37 ∨ q = 38 ∨ q = 39 ∨ q = 40 ∨ q = 41 ∨ q = 42 ∨ q = 43 ∨ q = 44 ∨ q = 45 ∨ q = 46 ∨ q = 47 ∨ q = 48 ∨ q = 49 ∨ q = 50 ∨ q = 51 ∨ q = 52 ∨ q = 53 ∨ q = 54 ∨ q = 55 ∨ q = 56 := by omega
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact ⟨f2,rfl,valid2,check2⟩
  · exact ⟨f3,rfl,valid3,check3⟩
  · exact ⟨f4,rfl,valid4,check4⟩
  · exact ⟨f5,rfl,valid5,check5⟩
  · exact ⟨f6,rfl,valid6,check6⟩
  · exact ⟨f7,rfl,valid7,check7⟩
  · exact ⟨f8,rfl,valid8,check8⟩
  · exact ⟨f9,rfl,valid9,check9⟩
  · exact ⟨f10,rfl,valid10,check10⟩
  · exact ⟨f11,rfl,valid11,check11⟩
  · exact ⟨f12,rfl,valid12,check12⟩
  · exact ⟨f13,rfl,valid13,check13⟩
  · exact ⟨f14,rfl,valid14,check14⟩
  · exact ⟨f15,rfl,valid15,check15⟩
  · exact ⟨f16,rfl,valid16,check16⟩
  · exact ⟨f17,rfl,valid17,check17⟩
  · exact ⟨f18,rfl,valid18,check18⟩
  · exact ⟨f19,rfl,valid19,check19⟩
  · exact ⟨f20,rfl,valid20,check20⟩
  · exact ⟨f21,rfl,valid21,check21⟩
  · exact ⟨f22,rfl,valid22,check22⟩
  · exact ⟨f23,rfl,valid23,check23⟩
  · exact ⟨f24,rfl,valid24,check24⟩
  · exact ⟨f25,rfl,valid25,check25⟩
  · exact ⟨f26,rfl,valid26,check26⟩
  · exact ⟨f27,rfl,valid27,check27⟩
  · exact ⟨f28,rfl,valid28,check28⟩
  · exact ⟨f29,rfl,valid29,check29⟩
  · exact ⟨f30,rfl,valid30,check30⟩
  · exact ⟨f31,rfl,valid31,check31⟩
  · exact ⟨f32,rfl,valid32,check32⟩
  · exact ⟨f33,rfl,valid33,check33⟩
  · exact ⟨f34,rfl,valid34,check34⟩
  · exact ⟨f35,rfl,valid35,check35⟩
  · exact ⟨f36,rfl,valid36,check36⟩
  · exact ⟨f37,rfl,valid37,check37⟩
  · exact ⟨f38,rfl,valid38,check38⟩
  · exact ⟨f39,rfl,valid39,check39⟩
  · exact ⟨f40,rfl,valid40,check40⟩
  · exact ⟨f41,rfl,valid41,check41⟩
  · exact ⟨f42,rfl,valid42,check42⟩
  · exact ⟨f43,rfl,valid43,check43⟩
  · exact ⟨f44,rfl,valid44,check44⟩
  · exact ⟨f45,rfl,valid45,check45⟩
  · exact ⟨f46,rfl,valid46,check46⟩
  · exact ⟨f47,rfl,valid47,check47⟩
  · exact ⟨f48,rfl,valid48,check48⟩
  · exact ⟨f49,rfl,valid49,check49⟩
  · exact ⟨f50,rfl,valid50,check50⟩
  · exact ⟨f51,rfl,valid51,check51⟩
  · exact ⟨f52,rfl,valid52,check52⟩
  · exact ⟨f53,rfl,valid53,check53⟩
  · exact ⟨f54,rfl,valid54,check54⟩
  · exact ⟨f55,rfl,valid55,check55⟩
  · exact ⟨f56,rfl,valid56,check56⟩

theorem all_families (q : Nat) (h1 : 2 ≤ q) (h2 : q ≤ 56) :
    ∃ y : Nat → Nat, StrictMono y ∧ (∀ t, y t % 2 = 1) ∧
      (∀ t, (Nat.digits 2 (y t)).sum = 4) ∧
      (∀ t n, 0 < n → n ≤ q → (Nat.digits 2 (y t ^ n)).sum % 2 = (if n=q then 1 else 0)) := by
  obtain ⟨f,hq,hv,hc⟩ := spectrum q h1 h2
  refine ⟨f.y,y_strictMono f hv,fun t => y_odd f t hv,fun t => y_four f t hv,?_⟩
  intro t n hn hle
  subst q
  exact parity f t n hv hc hn hle

/-- Kernel-reduced subrange; no native computation axioms. -/
theorem kernel_spectrum (q : Nat) (h1 : 2 ≤ q) (h2 : q ≤ 16) :
    ∃ f : Family, f.q = q ∧ f.valid ∧ check f.seed f.q f.T₀ f.B = true := by
  have h : q = 2 ∨ q = 3 ∨ q = 4 ∨ q = 5 ∨ q = 6 ∨ q = 7 ∨ q = 8 ∨ q = 9 ∨ q = 10 ∨ q = 11 ∨ q = 12 ∨ q = 13 ∨ q = 14 ∨ q = 15 ∨ q = 16 := by omega
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact ⟨f2,rfl,valid2,check2⟩
  · exact ⟨f3,rfl,valid3,check3⟩
  · exact ⟨f4,rfl,valid4,check4⟩
  · exact ⟨f5,rfl,valid5,check5⟩
  · exact ⟨f6,rfl,valid6,check6⟩
  · exact ⟨f7,rfl,valid7,check7⟩
  · exact ⟨f8,rfl,valid8,check8⟩
  · exact ⟨f9,rfl,valid9,check9⟩
  · exact ⟨f10,rfl,valid10,check10⟩
  · exact ⟨f11,rfl,valid11,check11⟩
  · exact ⟨f12,rfl,valid12,check12⟩
  · exact ⟨f13,rfl,valid13,check13⟩
  · exact ⟨f14,rfl,valid14,check14⟩
  · exact ⟨f15,rfl,valid15,check15⟩
  · exact ⟨f16,rfl,valid16,check16⟩

/-- The same infinite-family statement, restricted to the kernel-only range. -/
theorem kernel_all_families (q : Nat) (h1 : 2 ≤ q) (h2 : q ≤ 16) :
    ∃ y : Nat → Nat, StrictMono y ∧ (∀ t, y t % 2 = 1) ∧
      (∀ t, (Nat.digits 2 (y t)).sum = 4) ∧
      (∀ t n, 0 < n → n ≤ q → (Nat.digits 2 (y t ^ n)).sum % 2 = (if n=q then 1 else 0)) := by
  obtain ⟨f,hq,hv,hc⟩ := kernel_spectrum q h1 h2
  refine ⟨f.y,y_strictMono f hv,fun t => y_odd f t hv,fun t => y_four f t hv,?_⟩
  intro t n hn hle
  subst q
  exact parity f t n hv hc hn hle

end Spectrum
#print axioms Spectrum.all_families
#print axioms Spectrum.kernel_all_families
