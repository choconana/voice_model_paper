import io, sys
sys.stdout.reconfigure(encoding='utf-8')
for p in [
  r'd:\projects\codes\voice_models\paper\CVT_EVT_LITERATURE_SURVEY.md',
  r'd:\projects\codes\voice_models\paper\notes\Tier_A_core\aaen2017overdrive_edge_belting.md',
  r'd:\projects\codes\voice_models\paper\notes\Tier_A_core\hinrichs2026cvt_dataset.md',
  r'd:\projects\codes\voice_models\paper\notes\Tier_A_core\sol2023cvt_xgboost.md',
  r'd:\projects\codes\voice_models\paper\notes\Tier_A_core\proutskova2013phonation_detection.md',
]:
  with io.open(p,'r',encoding='utf-8') as f: t=f.read()
  print(p + ': lines=' + str(t.count(chr(10))+1) + ' bytes=' + str(len(t.encode('utf-8'))) + ' aaen_mentions=' + str(t.count('aaen')))