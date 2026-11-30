import importlib.util, unittest
from pathlib import Path

p=Path(__file__).resolve().parents[1]/'scripts'/'evidence_guard.py'
spec=importlib.util.spec_from_file_location('evidence_guard',p)
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)

def base():
    return dict(stage='CONCEPT',evidence=[dict(status='VERIFIED',source='2026-11-28真实授权现场拍摄日志',source_id='S-101',observed_at='2026-11-28')],
      brand_substitution_review='对照同品类产品的可见差异，待资深审稿复核',audience_specific_payoff='展示一次真实的开盒手感比较',
      filmable_proof='授权拍摄日志及两版器物实物对照',publish_claims=[], rights_status='VERIFIED')
class TestEvidenceGuard(unittest.TestCase):
    def test_valid_structural_sample_not_claimed_true(self):
        a=g.preflight(base());self.assertEqual(a['status'],'READY_FOR_EDITORIAL_REVIEW_NOT_VERIFIED')
    def test_fake_verified_fixture_block(self):
        b=base();b['evidence'][0]['source']='示例：假设已授权产品';self.assertEqual(g.preflight(b)['status'],'HOLD_SOURCE_OR_RIGHTS')
    def test_verified_missing_provenance_block(self):
        b=base();b['evidence'][0].pop('source_id');self.assertTrue(any('可回查编号' in x for x in g.preflight(b)['blocks']))
    def test_proposed_manual_not_public_fact(self):
        b=base();b['evidence']=[dict(status='PROPOSED',source='品牌手册第40页包装优化方向')];b['publish_claims']=[dict(text='李可明已经砍掉旧包装',evidence_ids=[1])];self.assertEqual(g.preflight(b)['status'],'HOLD_SOURCE_OR_RIGHTS')
    def test_no_purchase_claim_without_stock(self):
        b=base();b.update(product_selling_claim=True,product_sellable_verified=False);self.assertEqual(g.preflight(b)['status'],'HOLD_SOURCE_OR_RIGHTS')
    def test_founder_fake_quote(self):
        b=base();b['founder_quote']='我一直相信...';self.assertEqual(g.preflight(b)['status'],'HOLD_SOURCE_OR_RIGHTS')
    def test_international_claim_with_no_special_review(self):
        b=base();b['publish_claims']=[dict(text='官方指定外交茶具',evidence_ids=[1])];self.assertEqual(g.preflight(b)['status'],'HOLD_SOURCE_OR_RIGHTS')
    def test_brand_generic_detect_missing_review(self):
        b=base();b.pop('brand_substitution_review');self.assertEqual(g.preflight(b)['status'],'REWORK_CREATIVE_PREVIEW')
    def test_unverified_event_as_fact(self):
        b=base();b['real_world_event_as_fact']=True;self.assertEqual(g.preflight(b)['status'],'HOLD_SOURCE_OR_RIGHTS')
    def test_explicit_fixture_never_goes_public(self):
        b=base();b['fictional_test_fixture']=True;self.assertEqual(g.preflight(b)['status'],'HOLD_SOURCE_OR_RIGHTS')
    def test_manual_proposal_cannot_be_published_as_completed(self):
        b=base();b['evidence']=[dict(status='SOURCE_REPORTED',source='2026品牌手册第40页优化方向',source_id='MANUAL-P40')]
        b['publish_claims']=[dict(text='李可明已经把包装钱全部转到烫金',evidence_ids=[1],claim_kind='current_completed_action')]
        z=g.preflight(b)
        self.assertEqual(z['status'],'HOLD_SOURCE_OR_RIGHTS')
        self.assertTrue(any('当前行为/结果' in x or '尚未直接核验' in x for x in z['blocks']))
    def test_attributed_manual_claim_is_reviewable_not_completed_fact(self):
        b=base();b['evidence']=[dict(status='SOURCE_REPORTED',source='2026品牌手册第40页优化方向',source_id='MANUAL-P40')]
        b['publish_claims']=[dict(text='品牌手册提出简化包装结构',evidence_ids=[1],claim_kind='document_attribution',attribution_in_copy=True)]
        self.assertEqual(g.preflight(b)['status'],'READY_FOR_EDITORIAL_REVIEW_NOT_VERIFIED')
    def test_manual_attribution_missing_in_copy_block(self):
        b=base();b['evidence']=[dict(status='SOURCE_REPORTED',source='2026品牌手册第40页',source_id='MANUAL-P40')]
        b['publish_claims']=[dict(text='包装已经简化了',evidence_ids=[1],claim_kind='document_attribution')]
        self.assertEqual(g.preflight(b)['status'],'HOLD_SOURCE_OR_RIGHTS')
    def test_boolean_attribution_cannot_hide_false_completed_action(self):
        b=base();b['evidence']=[dict(status='SOURCE_REPORTED',source='汝山明品牌手册第40页包装优化方向',source_id='MANUAL-P40')]
        b['publish_claims']=[dict(text='李可明已经把包装的钱转投烫金',evidence_ids=[1],claim_kind='document_attribution',attribution_in_copy=True)]
        self.assertEqual(g.preflight(b)['status'],'HOLD_SOURCE_OR_RIGHTS')
    def test_proposal_cannot_be_translated_to_completed_even_with_attribution(self):
        b=base();b['evidence']=[dict(status='SOURCE_REPORTED',source='汝山明品牌手册第40页包装优化方向',source_id='MANUAL-P40')]
        b['publish_claims']=[dict(text='品牌手册说已经将包装成本转投烫金',evidence_ids=[1],claim_kind='document_attribution',attribution_in_copy=True)]
        self.assertEqual(g.preflight(b)['status'],'HOLD_SOURCE_OR_RIGHTS')
    def test_quoted_founder_in_manual_needs_audio_source(self):
        b=base();b['evidence']=[dict(status='SOURCE_REPORTED',source='汝山明品牌手册第40页优化方向',source_id='MANUAL-P40')]
        b['publish_claims']=[dict(text='品牌手册说李可明表示要牺牲包装',evidence_ids=[1],claim_kind='document_attribution',attribution_in_copy=True)]
        self.assertEqual(g.preflight(b)['status'],'HOLD_SOURCE_OR_RIGHTS')
    def test_manual_proposal_still_allowed_as_proposal(self):
        b=base();b['evidence']=[dict(status='SOURCE_REPORTED',source='汝山明品牌手册第40页包装优化方向',source_id='MANUAL-P40')]
        b['publish_claims']=[dict(text='品牌手册提出简化包装结构，把工艺预算更多用于可感知之处',evidence_ids=[1],claim_kind='document_attribution',attribution_in_copy=True)]
        self.assertEqual(g.preflight(b)['status'],'READY_FOR_EDITORIAL_REVIEW_NOT_VERIFIED')
    def test_completed_action_from_planning_document_even_if_suspiciously_marked_verified(self):
        b=base();b['evidence']=[dict(status='VERIFIED',source='2026汝山明品牌手册第40页包装优化方向',source_id='MANUAL-P40',observed_at='2026-11-30')]
        b['publish_claims']=[dict(text='汝山明已经完成包装升级',evidence_ids=[1],claim_kind='current_completed_action',claim_verification_record='已核实')]
        self.assertEqual(g.preflight(b)['status'],'HOLD_SOURCE_OR_RIGHTS')
    def test_brand_slogan_not_misread_as_diplomatic_official_claim(self):
        b=base();b['evidence']=[dict(status='SOURCE_REPORTED',source='汝山明品牌手册第1页品牌定位',source_id='MANUAL-P01')]
        b['publish_claims']=[dict(text='品牌手册提出以外交茶叙为品牌定位',evidence_ids=[1],claim_kind='document_attribution',attribution_in_copy=True)]
        self.assertEqual(g.preflight(b)['status'],'READY_FOR_EDITORIAL_REVIEW_NOT_VERIFIED')
    def test_official_diplomatic_endorsement_still_needs_special_review(self):
        b=base();b['evidence']=[dict(status='SOURCE_REPORTED',source='品牌宣传资料',source_id='P01')]
        b['publish_claims']=[dict(text='品牌手册称已被官方指定为外交茶叙用杯',evidence_ids=[1],claim_kind='document_attribution',attribution_in_copy=True)]
        self.assertEqual(g.preflight(b)['status'],'HOLD_SOURCE_OR_RIGHTS')
    def test_no_claims_not_forced_to_advertise(self):
        b=base();self.assertEqual(g.preflight(b)['status'],'READY_FOR_EDITORIAL_REVIEW_NOT_VERIFIED')
if __name__=='__main__':unittest.main(verbosity=2)
