import unittest, itertools, json, pathlib
from decimal import Decimal
from src.logistica.instance import carica_istanza, verifica_coerenza_csv
from src.logistica.search import cerca_esattamente
ROOT=pathlib.Path(__file__).resolve().parents[1]
class TestProgettoRivisto(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.inst=carica_istanza(ROOT/'dati/istanza_ferrara.json');cls.res=cerca_esattamente(cls.inst)
 def test_validazione_csv_e_fonti(self):
  self.assertEqual(verifica_coerenza_csv(self.inst,ROOT/'dati')['archi'],30)
 def test_domanda_totale(self):self.assertEqual(self.inst.domanda_totale,780)
 def test_permutazioni_complete(self):self.assertEqual(len(self.res.permutazioni_a),120)
 def test_tutte_partizioni(self):self.assertEqual(len(self.res.partizioni),15)
 def test_ottimo_indipendente_a(self):
  cs=self.inst.clienti
  independent=min(sum((self.inst.matrice[a][b] for a,b in zip((0,*p),(*p,0))),Decimal(0)) for p in itertools.permutations(cs))
  self.assertEqual(independent,self.res.migliore_a.km)
 def test_ottimo_indipendente_b(self):
  cs=self.inst.clienti;mat=self.inst.matrice;demand=self.inst.domande
  def dist(seq):return sum((mat[a][b] for a,b in zip((0,*seq),(*seq,0))),Decimal(0))
  best=[]
  for mask in itertools.product((0,1),repeat=5):
   x=tuple(i for i,v in zip(cs,mask) if v==0);y=tuple(i for i,v in zip(cs,mask) if v==1)
   if not x or not y or sum(demand[i] for i in x)>450 or sum(demand[i] for i in y)>450:continue
   best.extend(dist(p)+dist(q) for p in itertools.permutations(x) for q in itertools.permutations(y))
  self.assertEqual(min(best),sum((g.km for g in self.res.migliore_b),Decimal(0)))
 def test_capacita(self):
  self.assertLessEqual(self.res.migliore_a.kg,900)
  for p in self.res.migliore_b:self.assertLessEqual(p.kg,450)
 def test_partenza_rientro(self):
  for g in [self.res.migliore_a,*self.res.migliore_b]:self.assertEqual(g.nodi[0],g.nodi[-1])
 def test_ricarica_sito(self):
  data=json.loads((ROOT/'docs/dati/analisi_economica.json').read_text());out=json.loads((ROOT/'risultati/soluzioni_ottime.json').read_text())
  for s in ('scenario_A','scenario_B'):self.assertEqual(data[s]['km_totali'],out[s]['km_totali'])
 def test_cinque_clienti_una_volta(self):
  self.assertEqual(set(self.res.migliore_a.clienti),set(self.inst.clienti))
  self.assertEqual(set(self.res.migliore_b[0].clienti)|set(self.res.migliore_b[1].clienti),set(self.inst.clienti))
if __name__=='__main__':unittest.main()
