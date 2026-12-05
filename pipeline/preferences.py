"""Conservative, reproducible title-based themes; not reviewer acceptance criteria."""
import re
from urllib.parse import urlsplit

# Broad themes may overlap. No ratio or cross-year change is inferred from these counts.
THEMES = {
    'language': ('语言模型与推理', 'Language models & reasoning', r'language model|\bllms?\b|chain.of.thought|reasoning|\brlhf\b'),
    'multimodal': ('视觉语言与多模态', 'Vision-language & multimodal', r'multi.modal|multimodal|vision.language|\bvlms?\b|cross.modal'),
    'generation': ('生成与扩散模型', 'Generative & diffusion models', r'diffusion|generative|generation|flow.matching'),
    'geometry': ('三维重建与场景表示', '3D reconstruction & scenes', r'\b3d\b|\b4d\b|gaussian.splat|neural.radiance|\bnerf\b|reconstruct|point.cloud|scene.represent'),
    'video': ('视频理解与生成', 'Video understanding & generation', r'video|action.recognition|action.anticipation|temporal.grounding'),
    'perception': ('检测、分割与感知', 'Detection, segmentation & perception', r'object.detect|segment|perception|object.track|pose.estimat|depth.estimat'),
    'manipulation': ('操作与灵巧技能', 'Manipulation & dexterity', r'manipulat|grasp|dexter|tactile|bimanual|contact.rich'),
    'navigation': ('导航与运动控制', 'Navigation & locomotion', r'navigat|locomot|legged|quadruped|humanoid|motion.plan|trajectory|\bslam\b'),
    'robot-learning': ('策略学习与模仿', 'Policy learning & imitation', r'policy|policies|imitation|demonstration|behavior.clon|behaviour.clon|robot.learning'),
    'rl': ('强化学习与决策', 'Reinforcement learning & decisions', r'reinforcement|reward|bandit|markov.decision|offline.rl|online.rl'),
    'agents': ('智能体与协作', 'Agents & coordination', r'\bagents?\b|multi.agent|multiagent|coordination|multi.robot|tool.use'),
    'simulation': ('物理仿真与世界模型', 'Physics simulation & world models', r'simulat|sim.to.real|sim2real|real.to.sim|world.model|digital.twin|physics.based'),
    'evaluation': ('评测与数据集', 'Evaluation & datasets', r'benchmark|dataset|evaluation|evaluating|test.suite|data.curation'),
    'optimization': ('优化与学习理论', 'Optimization & learning theory', r'optimi[sz]|convergence|generalization|regret|gradient|statistical|sample.complexity'),
    'efficiency': ('高效训练与推理', 'Efficient training & inference', r'efficien|inference|quantiz|quantis|prun|spars|compress|serving|distributed.training|parallelism|\bgpu\b'),
    'trust': ('可靠性、安全与解释', 'Reliability, safety & interpretation', r'robust|safe|adversarial|privacy|fairness|interpret|explain|hallucinat|trust|alignment'),
    'retrieval': ('检索与知识增强', 'Retrieval & knowledge augmentation', r'retriev|\brag\b|search.engine|ranking|re.rank|question.answer|knowledge.graph'),
    'recommendation': ('推荐与个性化', 'Recommendation & personalization', r'recommend|personali[sz]|collaborative.filter|user.model'),
    'linguistics': ('多语言与语言分析', 'Multilingual & linguistic analysis', r'multiling|cross.ling|translation|low.resource|linguistic|syntactic|parsing|morpholog|tokeniz'),
    'interaction': ('人机交互与协作', 'Human-robot interaction', r'human.robot|human.agent|social.robot|interaction|user.study|user.studies|nonverbal|gaze'),
    'graphics': ('渲染、几何与动画', 'Rendering, geometry & animation', r'render|mesh|animation|geometr|texture|material|light.transport|ray.trac'),
    'planning': ('规划、博弈与推理', 'Planning, games & inference', r'planning|game.theor|mechanism.design|auction|social.choice|equilibrium|equilibria|negotiation|constraint.satisfaction'),
}

def summarize_titles(titles, limit=4):
    titles=list(dict.fromkeys(' '.join(x.split()) for x in titles if isinstance(x,str) and x.strip()))
    counts={key:sum(bool(re.search(value[2],title,re.I)) for title in titles) for key,value in THEMES.items()}
    threshold=max(3,round(len(titles)*0.01))
    topics=sorted((key for key,n in counts.items() if n>=threshold),key=lambda key:(-counts[key],key))[:limit]
    return topics,counts

def validate_preferences(catalog,data,coverage):
    ids={s['id'] for s in catalog['series']}
    if set(data['series'])!=ids:raise ValueError('Theme series must match the catalog')
    if not all(data['method'].get(k) for k in ['zh','en']):raise ValueError('Bilingual method required')
    for cid,rows in data['series'].items():
        expected=coverage['editions'][cid][-3:]
        if sorted(r['year'] for r in rows)!=expected:raise ValueError(f'{cid}: use three actual editions')
        for row in rows:
            if row['status'] not in ['derived','pending']:raise ValueError('Unsupported theme status')
            if row['status']=='pending':
                if row['topics']:raise ValueError('Unverified sources cannot support themes')
                continue
            u=urlsplit(row.get('source') or '')
            if u.scheme!='https' or not u.hostname or u.username or u.password:raise ValueError('HTTPS index required')
            if row.get('basis')!='accepted-title-keywords-v1' or row.get('sampleSize',0)<20:raise ValueError('Accepted-title evidence required')
            if len(row.get('sourceSha256',''))!=64:raise ValueError('Source snapshot hash required')
            if not row.get('scope',{}).get('zh') or not row.get('scope',{}).get('en'):raise ValueError('Index scope required')
            if not row['topics'] or len(row['topics'])>4 or any(k not in data['topics'] for k in row['topics']):raise ValueError('Unsupported themes')
    return data
