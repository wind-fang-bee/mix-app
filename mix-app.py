import streamlit as st

# --- 页面设置 ---
st.set_page_config(page_title="Ch5-3: 混合性质变化", layout="centered")

# --- 侧边栏：老师模式 ---
st.sidebar.title("🔧 调试设置")
unlock_all = st.sidebar.checkbox("我是老师 (一键解锁所有关卡)", value=False)

# --- 初始化状态 ---
if 'level_mix' not in st.session_state:
    st.session_state.level_mix = 1 
if 'q_status_mix' not in st.session_state:
    st.session_state.q_status_mix = {} 

# --- 核心函数 ---
def create_question(q_id, q_text, options, correct_idx, recall_title, recall_content):
    st.markdown(f"#### Q{q_id}: {q_text}")
    key = f"q_{q_id}_mix"
    user_choice = st.radio("请选择：", options, key=key, index=None)
    submit = st.button(f"提交 Q{q_id}", key=f"btn_{q_id}_mix")
    
    is_correct = False
    if submit and user_choice:
        if options.index(user_choice) == correct_idx:
            st.success("✅ 正确！")
            st.session_state.q_status_mix[q_id] = True
            is_correct = True
        else:
            st.error("❌ 错误")
            st.session_state.q_status_mix[q_id] = False
            with st.expander(f"💡 {recall_title} (点我补课)", expanded=True):
                st.info(recall_content)
    elif st.session_state.q_status_mix.get(q_id, False):
        st.success("✅ 已通过")
        is_correct = True
    st.markdown("---")
    return is_correct

# --- 标题区 ---
st.title("🍹 第五章 第3节：流体混合过程热力学性质变化")
st.write("把两种纯液体倒在一起，会发热吗？体积会变吗？这一节我们算这笔账。")
st.info("🎯 **任务**：区分“理想混合”与“真实混合”，掌握 $\\Delta M_{mix}$ 的计算。")

# ==========================================
# 关卡 1：定义与物理意义 (Definition)
# ==========================================
st.header("第一关：混合的前后差异 ⚖️")
st.caption("混合性质变化 = 混合后的状态 - 混合前的纯状态。")

# Q1: 定义式
q1_ok = create_question(
    q_id=1,
    q_text="对于混合过程性质变化 $\\Delta M_{mix}$，其数学定义式为：",
    options=[
        "M - Σ xi * Mi (真实溶液性质 - 纯组分性质之和)",
        "M - M_ideal (真实溶液性质 - 理想溶液性质)",
        "Σ xi * bar_Mi (各组分偏摩尔性质之和)",
        "M_ideal - M"
    ],
    correct_idx=0,
    recall_title="Before & After",
    recall_content="**变化量 = 终态 - 初态**\n\n"
                   "- **终态**：混合后的真实溶液摩尔性质 $M$。\n"
                   "- **初态**：混合前各纯组分隔离存在的状态 $\\sum x_i M_i$。\n"
                   "所以 $\\Delta M_{mix} = M - \\sum x_i M_i$。\n"
                   "结合上一节的知识，它也可以写成 $\\Delta M_{mix} = \\sum x_i (\\bar{M}_i - M_i)$。"
)

# Q2: 符号的含义
q2_ok = create_question(
    q_id=2,
    q_text="如果测量发现某二元混合物的 $\\Delta H_{mix} > 0$，这意味着混合过程是：",
    options=[
        "放热的 (Exothermic)，溶液变热",
        "吸热的 (Endothermic)，溶液变冷",
        "绝热的",
        "理想的"
    ],
    correct_idx=1,
    recall_title="吸热 vs 放热",
    recall_content="**H 增加 = 吸热**\n\n"
                   "$\\Delta H_{mix} = H_{solution} - H_{pure} > 0$，说明混合后的焓比混合前高。\n"
                   "系统需要从外界吸收热量来完成混合，或者消耗自身的内能（导致温度降低）。\n"
                   "所以 $\\Delta H_{mix} > 0$ 是**吸热**过程（溶液变冷）。"
)

# --- 判定 1 ---
if (q1_ok and q2_ok) or unlock_all:
    if st.session_state.level_mix < 2:
        st.session_state.level_mix = 2
    st.success("🎉 第一关通关！看来你已经拿起了“算盘”。")
else:
    st.warning("🔒 下一关已锁定。")

# ==========================================
# 关卡 2：理想混合 (Ideal Mixing)
# ==========================================
if st.session_state.level_mix >= 2 or unlock_all:
    st.header("第二关：完美的理想国 (Ideal Solution) 🦄")
    st.caption("理想溶液（Ideal Solution）是我们的基准标尺。")

    # Q3: 理想的体积与焓
    q3_ok = create_question(
        q_id=3,
        q_text="形成**理想溶液**（或理想气体混合物）时，下列哪组性质变化为 **0**？",
        options=[
            "ΔG_mix 和 ΔS_mix",
            "ΔV_mix 和 ΔH_mix",
            "ΔV_mix 和 ΔS_mix",
            "ΔH_mix 和 ΔG_mix"
        ],
        correct_idx=1,
        recall_title="无相互作用变化",
        recall_content="**个头不变，感情不变**\n\n"
                   "理想混合假设分子间作用力没有变化（或者A-A, B-B, A-B作用力相等）。\n"
                   "因此：\n"
                   "- 不会膨胀或收缩：$\\Delta V_{mix}^{id} = 0$\n"
                   "- 不会吸热或放热：$\\Delta H_{mix}^{id} = 0$"
    )

    # Q4: 理想的熵与自由能
    q4_ok = create_question(
        q_id=4,
        q_text="虽然 $\\Delta H = 0$，但理想混合依然能自发进行，这是因为 $\\Delta S_{mix}^{id}$ 总是____，导致 $\\Delta G_{mix}^{id}$ 总是____。",
        options=[
            "正，负 (熵增，G减)",
            "负，正 (熵减，G增)",
            "0，0",
            "正，正"
        ],
        correct_idx=0,
        recall_title="混乱度即驱动力",
        recall_content="**这就是为什么混合容易分离难**\n\n"
                   "混合增加了系统的混乱度，所以熵变 $\\Delta S_{mix}^{id} = -R \\sum x_i \\ln x_i$ 永远是**正值**。\n"
                   "根据 $G = H - TS$，由于 $H$ 不变，$S$ 增加，所以 $G$ 必然**减小** ($\\Delta G < 0$)。\n"
                   "这意味着理想混合永远是**自发**的。"
    )

    if (q3_ok and q4_ok) or unlock_all:
        if st.session_state.level_mix < 3:
            st.session_state.level_mix = 3
        st.success("🎉 第二关通关！理想模型虽然简单，但是分析问题的起点。")
    else:
        st.warning("🔒 最终关已锁定。")

# ==========================================
# 关卡 3：超额性质 (Excess Properties)
# ==========================================
if st.session_state.level_mix >= 3 or unlock_all:
    st.header("第三关：现实的偏差 (Excess) 📉")
    st.caption("现实总是骨感的，真实溶液和理想溶液的差值，我们称为超额性质。")

    # Q5: 超额性质定义
    q5_ok = create_question(
        q_id=5,
        q_text="超额性质 $M^E$ 的定义是“真实溶液性质”与“同温同压同组成下的理想溶液性质”之差。对于体积，即 $V^E = V - V^{id}$。它也等于：",
        options=[
            "ΔV_mix (真实混合体积变化)",
            "ΔV_mix - ΔV_mix_ideal (真实混合变化 - 理想混合变化)",
            "纯组分体积之和",
            "0"
        ],
        correct_idx=1,
        recall_title="偏差的偏差？",
        recall_content="**其实就是真实的混合效应**\n\n"
                   "因为理想混合的体积变化 $\\Delta V_{mix}^{id} = 0$。\n"
                   "所以 $V^E = \\Delta V_{mix} - 0 = \\Delta V_{mix}$。\n"
                   "同理 $H^E = \\Delta H_{mix}$。\n"
                   "**注意**：这只对 V 和 H 成立。对于 G 和 S，因为理想混合变化不为0，所以 $G^E \\neq \\Delta G_{mix}$。"
    )

    # Q6: 活度系数的联系
    q6_ok = create_question(
        q_id=6,
        q_text="超额吉布斯自由能 $G^E$ 与我们常用的**活度系数 (Activity Coefficient) $\\gamma_i$** 有着直接关系，这个关系式是：",
        options=[
            "G^E / RT = Σ xi * ln(γi)",
            "G^E / RT = Σ xi * γi",
            "G^E = R * T * ln(γi)",
            "无关"
        ],
        correct_idx=0,
        recall_title="非理想性的度量",
        recall_content="**这是第五章的核心公式之一**\n\n"
                   "活度系数 $\\gamma_i$ 就是用来描述偏离理想溶液程度的参数。\n"
                   "$G^E/RT = \\sum x_i \\ln \\gamma_i$\n"
                   "如果 $\\gamma_i = 1$ (理想溶液)，则 $\\ln \\gamma_i = 0$，故 $G^E = 0$。\n"
                   "这个公式是连接宏观实验数据 ($G^E$) 和微观组分性质 ($\\gamma$) 的桥梁。"
    )

    if (q5_ok and q6_ok) or unlock_all:
        st.success("🏆 全通关！\n\n"
                   "总结一下：\n"
                   "1. **混合性质变化** $\\Delta M_{mix}$ 算的是“合体前后”的账。\n"
                   "2. **理想混合**不生热、不变胖，只增加混乱度。\n"
                   "3. **超额性质** $M^E$ 是真实世界对理想世界的修正，它直接对应活度系数。")
