import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Ensure figs directory exists relative to script
FIGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figs")
os.makedirs(FIGS_DIR, exist_ok=True)

# Set standard plotting style for academic publication
plt.rcParams.update({
    "font.size": 11,
    "axes.labelsize": 12,
    "axes.titlesize": 14,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "legend.fontsize": 10,
    "figure.titlesize": 16,
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"]
})

# Muted, professional academic palette
COLOR_BASE = "#4f6d7a"       # Slate Blue-Grey for Base models
COLOR_MARAG = "#e25f38"      # Coral/Orange for HMD-MA-RAG++
COLOR_BASELINE1 = "#a3b18a"  # Muted Green
COLOR_BASELINE2 = "#b8c0ff"  # Muted Lilac
COLOR_BASELINE3 = "#f3c68f"  # Warm Gold
COLOR_TEXT = "#222222"       # Dark charcoal text
COLOR_BORDER = "#4a4a4a"     # Border color


def plot_baseline_comparison():
    """Generates Fig. 5: paradigm comparison bar chart (7 medical benchmarks average)."""
    fig, ax = plt.subplots(figsize=(8.6, 4.9), dpi=300)

    paradigms = [
        "Zero-Shot\nBackbone\n(MA-RAG Base)",
        "Naive RAG\n(SR-RAG)",
        "Prompt\nScaling\n(Multi-Refine)",
        "Adaptive RAG\n(TC-RAG)",
        "Multi-Agent\n(MDAgents)",
        "HMD-MA-RAG++\n(Ours)"
    ]
    accuracies = [55.40, 56.23, 56.80, 57.40, 58.20, 62.20]
    colors = [COLOR_BASE, COLOR_BASELINE1, COLOR_BASELINE2, COLOR_BASELINE3, "#9b5de5", COLOR_MARAG]

    bars = ax.bar(paradigms, accuracies, color=colors, width=0.52, edgecolor="#333333", linewidth=1.2)

    ax.set_axisbelow(True)
    ax.yaxis.grid(True, linestyle="--", alpha=0.6, color="#cccccc")
    ax.set_ylabel("Average Accuracy (%)", fontweight="bold", labelpad=10)
    ax.set_ylim(50, 65)
    ax.set_title("Performance Comparison across RAG Paradigms\n(7 Medical Benchmarks Average)", fontweight="bold", fontsize=13, pad=15)

    for i, bar in enumerate(bars):
        height = bar.get_height()
        ax.annotate(
            f"{height:.2f}%",
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold" if i == 5 else "normal"
        )
        if i == 5:
            bar.set_linewidth(2.0)
            bar.set_edgecolor("#c0392b")

    plt.tight_layout()
    plt.savefig(os.path.join(FIGS_DIR, "baseline_comparison.png"), dpi=300, bbox_inches="tight")
    plt.savefig(os.path.join(FIGS_DIR, "baseline_comparison.pdf"), format="pdf", bbox_inches="tight")
    plt.close()
    print("Generated baseline comparison plots (Fig. 5).")


def plot_benchmark_gains():
    """Generates Fig. 4: per-benchmark accuracy gains across 7 medical benchmarks."""
    fig, ax = plt.subplots(figsize=(10.2, 5.5), dpi=300)

    benchmarks = [
        "MedQA\n(USMLE)",
        "MedMCQA",
        "Medbullets",
        "MMLU-Pro\n(Medical)",
        "NEJM\n(Clinical)",
        "MedExpQA",
        "MedXpertQA\n(Complex)",
        "Domain\nAverage"
    ]

    base_acc = [71.10, 61.30, 51.00, 64.90, 56.00, 67.20, 16.10, 55.40]
    marag_acc = [76.50, 66.80, 59.40, 70.50, 60.80, 72.40, 22.00, 62.20]
    gains = [m - b for b, m in zip(base_acc, marag_acc)]

    x = np.arange(len(benchmarks))
    width = 0.35

    ax.bar(x - width / 2, base_acc, width, label="MA-RAG Base (Qwen3-8B)", color=COLOR_BASE, edgecolor="#444444", linewidth=1)
    rects_marag = ax.bar(x + width / 2, marag_acc, width, label="HMD-MA-RAG++ (Ours)", color=COLOR_MARAG, edgecolor="#444444", linewidth=1.2)

    rects_marag[-1].set_edgecolor("#c0392b")
    rects_marag[-1].set_linewidth(1.8)

    ax.set_axisbelow(True)
    ax.yaxis.grid(True, linestyle="--", alpha=0.6, color="#cccccc")
    ax.set_ylabel("Accuracy (%)", fontweight="bold", labelpad=10)
    ax.set_title("Medical Q&A Benchmark Performance: MA-RAG vs. HMD-MA-RAG++", fontweight="bold", fontsize=14, pad=18)
    ax.set_xticks(x)
    ax.set_xticklabels(benchmarks, fontweight="normal")
    ax.set_ylim(0, 92)
    ax.legend(loc="upper right", framealpha=0.95, facecolor="#ffffff", edgecolor="#cccccc")

    for i in range(len(benchmarks)):
        b_val = base_acc[i]
        m_val = marag_acc[i]
        gain = gains[i]

        ax.annotate(
            f"{b_val:.1f}%",
            xy=(x[i] - width / 2, b_val),
            xytext=(0, 2),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=8
        )
        ax.annotate(
            f"{m_val:.1f}%",
            xy=(x[i] + width / 2, m_val),
            xytext=(0, 2),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=8,
            fontweight="bold"
        )
        highest = max(b_val, m_val)
        ax.annotate(
            f"+{gain:.1f}%",
            xy=(x[i], highest),
            xytext=(0, 14),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
            color="#b83b1d",
            fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.2", fc="#fff2f0", ec="#ffccc7", lw=0.8)
        )

    plt.tight_layout()
    plt.savefig(os.path.join(FIGS_DIR, "benchmark_gains.png"), dpi=300, bbox_inches="tight")
    plt.savefig(os.path.join(FIGS_DIR, "benchmark_gains.pdf"), format="pdf", bbox_inches="tight")
    plt.close()
    print("Generated benchmark gains plots (Fig. 4).")


def plot_local_validation():
    """Generates Fig. 2: local validation accuracy/rejection and latency trade-offs."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.8), dpi=300)

    categories = ["Factual Accuracy\n(Domain Qs)", "Nonsense Rejection"]
    base_vals = [96.7, 0.0]
    marag_vals = [100.0, 100.0]

    x = np.arange(len(categories))
    width = 0.30

    ax1.bar(x - width / 2, base_vals, width, label="Base (Llama-3.1-8B-instant)", color=COLOR_BASE, edgecolor="#444444")
    ax1.bar(x + width / 2, marag_vals, width, label="HMD-MA-RAG++", color=COLOR_MARAG, edgecolor="#444444", linewidth=1.2)

    ax1.set_axisbelow(True)
    ax1.yaxis.grid(True, linestyle="--", alpha=0.6, color="#cccccc")
    ax1.set_ylabel("Success Rate (%)", fontweight="bold")
    ax1.set_xticks(x)
    ax1.set_xticklabels(categories, fontweight="bold")
    ax1.set_ylim(0, 124)
    ax1.set_yticks(range(0, 101, 20))
    ax1.set_title("Accuracy & Safety Comparison", fontweight="bold", fontsize=12, pad=12)
    ax1.legend(loc="upper center", ncol=2, frameon=True, framealpha=0.95, facecolor="#ffffff", edgecolor="#cccccc", fontsize=8.5)

    for i in range(len(categories)):
        ax1.annotate(f"{base_vals[i]:.1f}%", xy=(x[i] - width / 2, base_vals[i]), xytext=(0, 3), textcoords="offset points", ha="center", va="bottom", fontsize=9)
        ax1.annotate(f"{marag_vals[i]:.1f}%", xy=(x[i] + width / 2, marag_vals[i]), xytext=(0, 3), textcoords="offset points", ha="center", va="bottom", fontsize=9, fontweight="bold")

    models = ["Base Model\n(Llama-3.1-8B-instant)", "HMD-MA-RAG++\n(Full Pipeline)"]
    latencies = [1.04, 10.60]
    colors = [COLOR_BASE, COLOR_MARAG]

    bars_lat = ax2.bar(models, latencies, color=colors, width=0.40, edgecolor="#444444", linewidth=1.2)
    ax2.set_axisbelow(True)
    ax2.yaxis.grid(True, linestyle="--", alpha=0.6, color="#cccccc")
    ax2.set_ylabel("Average Latency per Query (seconds)", fontweight="bold")
    ax2.set_ylim(0, 13)
    ax2.set_title("Computation Latency Trade-off", fontweight="bold", fontsize=12, pad=12)

    for bar in bars_lat:
        height = bar.get_height()
        ax2.annotate(f"{height:.2f} s", xy=(bar.get_x() + bar.get_width() / 2, height), xytext=(0, 3), textcoords="offset points", ha="center", va="bottom", fontsize=10, fontweight="bold")

    plt.suptitle("Local Validation Set Trade-offs: Quality vs. Latency", fontweight="bold", fontsize=14, y=0.98)
    plt.tight_layout()
    plt.savefig(os.path.join(FIGS_DIR, "local_validation_metrics.png"), dpi=300, bbox_inches="tight")
    plt.savefig(os.path.join(FIGS_DIR, "local_validation_metrics.pdf"), format="pdf", bbox_inches="tight")
    plt.close()
    print("Generated local validation plots (Fig. 2).")


def draw_architecture_diagram():
    """Generates Fig. 1: clean, non-overlapping HMD-MA-RAG++ system architecture diagram."""
    fig, ax = plt.subplots(figsize=(15.5, 9.6), dpi=300)
    ax.set_xlim(0, 15.5)
    ax.set_ylim(0, 9.8)
    ax.axis("off")

    def draw_node(text, center, width, height, fill, border, text_color=COLOR_TEXT, font_w="normal", font_s=9.5, style="round"):
        cx, cy = center
        w_half, h_half = width / 2, height / 2
        if style == "round":
            patch = mpatches.FancyBboxPatch(
                (cx - w_half, cy - h_half), width, height,
                boxstyle="round,pad=0.03,rounding_size=0.12",
                facecolor=fill, edgecolor=border, linewidth=1.8, zorder=3
            )
        elif style == "diamond":
            coords = [[cx - w_half, cy], [cx, cy + h_half], [cx + w_half, cy], [cx, cy - h_half]]
            patch = mpatches.Polygon(coords, facecolor=fill, edgecolor=border, linewidth=1.8, zorder=3)
        else:
            patch = mpatches.Rectangle(
                (cx - w_half, cy - h_half), width, height,
                facecolor=fill, edgecolor=border, linewidth=1.8, zorder=3
            )
        ax.add_patch(patch)
        ax.text(cx, cy, text, ha="center", va="center", color=text_color, fontweight=font_w, fontsize=font_s, zorder=4, multialignment="center")
        return center

    def draw_arrow(start, end, color="#4a5568", lw=1.7, style="->", rad=0.0):
        conn_style = f"arc3,rad={rad}" if rad else "arc3,rad=0"
        ax.annotate(
            "",
            xy=end,
            xytext=start,
            arrowprops=dict(arrowstyle=style, color=color, lw=lw, shrinkA=0, shrinkB=0, mutation_scale=13, connectionstyle=conn_style),
            zorder=2
        )

    def draw_label(x, y, text, color="#334155", fontsize=8.5, ha="center", va="center"):
        ax.text(
            x, y, text, ha=ha, va=va, fontsize=fontsize, fontweight="bold", color=color, zorder=5,
            bbox=dict(boxstyle="round,pad=0.16", fc="#ffffff", ec="none", alpha=0.92)
        )

    # ------------------ TITLES ------------------
    ax.text(7.75, 9.45, "HMD-MA-RAG++: Hierarchical Domain Routing & Consensus Verification", ha="center", va="center", fontsize=15.5, fontweight="bold", color="#0f172a")
    ax.text(7.75, 9.05, "Multi-Agent Debate Arena, Cross-Encoder Reranking, and Guardian Safety Gate", ha="center", va="center", fontsize=11, color="#475569")

    # ------------------ COLUMN 1: ROUTER LAYER ------------------
    router_frame = mpatches.FancyBboxPatch(
        (0.35, 2.25), 3.15, 6.45,
        boxstyle="round,pad=0.05,rounding_size=0.15",
        facecolor="#f8fafc", edgecolor="#cbd5e1", linewidth=1.4, zorder=1
    )
    ax.add_patch(router_frame)
    ax.text(1.925, 8.50, "Hierarchical Query Router", ha="center", va="center", fontsize=10.5, fontweight="bold", color="#334155", zorder=2)

    draw_node("User Query\n(Medical / Legal / Finance / Other)", (1.925, 7.60), 2.75, 0.85, "#ffffff", COLOR_BORDER, font_w="bold", font_s=9.5)
    draw_node("Master Domain Router\n(Temp-0 LLM Classifier &\nIntent Recognition)", (1.925, 5.75), 2.75, 1.05, "#e2e8f0", "#334155", font_w="bold", font_s=9.5)
    draw_node("Safety Block (Router)\nImmediate OOD Reject (<1.2 s)", (1.925, 3.05), 2.75, 0.85, "#fee2e2", "#b91c1c", text_color="#991b1b", font_w="bold", font_s=9.0)

    draw_arrow((1.925, 7.15), (1.925, 6.30))
    draw_arrow((1.925, 5.20), (1.925, 3.50), color="#b91c1c")
    draw_label(1.925, 4.35, "Other / Nonsense", color="#b91c1c")

    # ------------------ COLUMN 2-3: MEDICAL DEBATE ARENA & REFINEMENT ------------------
    arena_frame = mpatches.FancyBboxPatch(
        (4.15, 3.85), 10.95, 4.85,
        boxstyle="round,pad=0.05,rounding_size=0.15",
        facecolor="#f5f8ff", edgecolor="#93c5fd", linewidth=1.6, linestyle="--", zorder=1
    )
    ax.add_patch(arena_frame)
    ax.text(9.625, 8.50, "Domain-Isolated Multi-Agent Debate Arena (Medical Arena; mirrored for Legal & Financial)", ha="center", va="center", fontsize=10.5, fontweight="bold", color="#1e40af", zorder=2)

    # Experts panel (top left inside arena)
    draw_node("Expert A\nPrimary Care\n(Guidelines)", (5.15, 7.45), 1.55, 1.00, "#fff7ed", "#ea580c", font_w="bold", font_s=8.8)
    draw_node("Expert B\nSpecialist\n(Differentials)", (6.90, 7.45), 1.55, 1.00, "#fff7ed", "#ea580c", font_w="bold", font_s=8.8)
    draw_node("Expert C\nEmergency\n(Red Flags)", (8.65, 7.45), 1.55, 1.00, "#fff7ed", "#ea580c", font_w="bold", font_s=8.8)

    # Cross-Critique & Moderator stacked cleanly under Experts
    draw_node("Stage 2: Inter-Agent Cross-Critique & Revision\n(Check Clinical Inaccuracies & Unsupported Claims)", (6.90, 5.95), 5.05, 0.78, "#ffedd5", "#ea580c", font_s=9.0)
    draw_node("Stage 3: Moderator Synthesis\n(Consolidate Debater Stances into Draft Answer)", (6.90, 4.65), 5.05, 0.78, "#ffedd5", "#ea580c", font_s=9.0)

    # Arrows Experts -> Critique -> Moderator
    draw_arrow((5.15, 6.92), (5.60, 6.37))
    draw_arrow((6.90, 6.92), (6.90, 6.37))
    draw_arrow((8.65, 6.92), (8.20, 6.37))
    draw_arrow((6.90, 5.53), (6.90, 5.07))

    # Guardian & Consensus Judge (bottom right of arena)
    draw_node("Guardian & Consensus Judge\nConsensus: Yes/No | Confidence: H/M/L", (12.15, 4.65), 4.00, 0.92, "#fef3c7", "#d97706", font_w="bold", font_s=9.2)
    draw_arrow((9.45, 4.65), (10.12, 4.65))

    # Refinement Loop (top right of arena)
    draw_node("RAG Refinement Loop\nQueryGen + External KB (MedCorp)", (12.45, 6.10), 4.20, 0.75, "#e2e8f0", "#475569", font_s=8.8)
    draw_node("Cross-Encoder Reranker\n(Reorders Prior Answers, 0–10 Scale)", (12.45, 7.45), 4.20, 0.78, "#e0e7ff", "#4338ca", font_w="bold", font_s=8.8)

    draw_arrow((12.45, 5.14), (12.45, 5.70), color="#4338ca")
    draw_label(13.65, 5.42, "No Consensus (r < R)", color="#4338ca", fontsize=8.0)
    draw_arrow((12.45, 6.50), (12.45, 7.03), color="#4338ca")
    draw_arrow((10.32, 7.45), (9.46, 7.45), color="#4338ca")

    # ------------------ ROUTING ARROWS FROM MASTER ROUTER ------------------
    # Medical route up-right into arena
    ax.plot([3.32, 3.80, 3.80], [6.05, 6.05, 7.45], color="#ea580c", lw=1.8, zorder=2)
    draw_arrow((3.80, 7.45), (4.34, 7.45), color="#ea580c")
    draw_label(3.80, 6.80, "Medical", color="#c2410c", fontsize=8.5)

    # ------------------ LOWER ISOLATED ARENAS & FINAL OUTPUTS ------------------
    # Legal & Financial isolated debate arenas (bottom center-left)
    draw_node("Legal Debate Arena (Isolated)\n3 Experts: Statute · Corp/Const · Defense\n+ Moderator & Legal Guardian", (5.95, 2.75), 3.60, 0.95, "#dbeafe", "#1d4ed8", font_s=8.6)
    draw_node("Financial Debate Arena (Isolated)\n3 Experts: Planner · Quant · Risk/Comp.\n+ Moderator & Financial Guardian", (5.95, 1.35), 3.60, 0.95, "#dcfce7", "#15803d", font_s=8.6)

    # Routing lines from Master Router -> Legal & Financial
    ax.plot([3.32, 3.80, 3.80], [5.55, 5.55, 2.75], color="#1d4ed8", lw=1.7, zorder=2)
    draw_arrow((3.80, 2.75), (4.12, 2.75), color="#1d4ed8")
    draw_label(3.80, 3.60, "Legal", color="#1d4ed8", fontsize=8.5)

    ax.plot([3.32, 3.65, 3.65], [5.30, 5.30, 1.35], color="#15803d", lw=1.7, zorder=2)
    draw_arrow((3.65, 1.35), (4.12, 1.35), color="#15803d")
    draw_label(3.65, 2.15, "Financial", color="#15803d", fontsize=8.5)

    # Guardian Exit 1: Verified Answer -> Summarization Agent
    draw_node("Verified Domain Answer\n(Consensus = Yes, Conf = H/M)", (10.15, 2.75), 3.25, 0.85, "#dcfce7", "#15803d", font_w="bold", font_s=8.8)
    draw_arrow((10.85, 4.17), (10.15, 3.20), color="#15803d")
    draw_label(9.85, 3.65, "Verified", color="#15803d", fontsize=8.2)

    # Guardian Exit 2: Safety Block (Low Conf or r == R)
    draw_node("Safety Block / Warning\n(Low Conf. or No Consensus at r=R)", (13.60, 2.75), 3.00, 0.85, "#fee2e2", "#b91c1c", text_color="#991b1b", font_w="bold", font_s=8.5)
    draw_arrow((13.20, 4.17), (13.60, 3.20), color="#b91c1c")
    draw_label(14.10, 3.65, "Low Conf. / Block", color="#b91c1c", fontsize=8.2)

    # Summarization Agent & Final Output (bottom right)
    draw_node("Summarization Agent\n(Synthesizes Multi-Domain Outputs)", (10.15, 1.35), 3.25, 0.85, "#e2e8f0", "#334155", font_w="bold", font_s=8.8)
    draw_node("Final Verified Response\n(Hallucination-Gated Output)", (13.60, 1.35), 3.00, 0.85, "#bbf7d0", "#166534", font_w="bold", font_s=9.0)

    # Connect Legal, Finance, Medical Verified -> Summarizer -> Final Response
    draw_arrow((7.78, 2.75), (8.50, 1.55), color="#1d4ed8")
    draw_arrow((7.78, 1.35), (8.50, 1.35), color="#15803d")
    draw_arrow((10.15, 2.30), (10.15, 1.80), color="#15803d")
    draw_arrow((11.80, 1.35), (12.08, 1.35), color="#166534")

    # ------------------ LEGEND (Bottom Left) ------------------
    legend_rect = mpatches.FancyBboxPatch(
        (0.35, 0.45), 3.15, 1.55,
        boxstyle="round,pad=0.04,rounding_size=0.10",
        facecolor="#ffffff", edgecolor="#cbd5e1", linewidth=1.2, zorder=1
    )
    ax.add_patch(legend_rect)
    ax.text(0.55, 1.80, "Legend:", ha="left", va="center", fontsize=9.2, fontweight="bold", color="#0f172a", zorder=2)

    legend_items = [
        ("#e2e8f0", "#334155", "Router, Retrieval & Summarizer"),
        ("#fff7ed", "#ea580c", "Debater Experts & Moderator"),
        ("#fef3c7", "#d97706", "Guardian & Consensus Judge"),
        ("#dcfce7", "#15803d", "Verified / Final Safe Output"),
        ("#fee2e2", "#b91c1c", "Safety Block (Router / Guardian)")
    ]
    for idx, (fc, ec, lbl) in enumerate(legend_items):
        yy = 1.52 - idx * 0.24
        ax.add_patch(mpatches.Rectangle((0.55, yy - 0.07), 0.26, 0.14, facecolor=fc, edgecolor=ec, lw=1.2, zorder=2))
        ax.text(0.90, yy, lbl, ha="left", va="center", fontsize=8.0, color="#334155", zorder=2)

    plt.tight_layout()
    plt.savefig(os.path.join(FIGS_DIR, "architecture_diagram.png"), dpi=300, bbox_inches="tight")
    plt.savefig(os.path.join(FIGS_DIR, "architecture_diagram.pdf"), format="pdf", bbox_inches="tight")
    plt.close()
    print("Generated architecture diagram plots (Fig. 1).")


if __name__ == "__main__":
    plot_baseline_comparison()
    plot_benchmark_gains()
    plot_local_validation()
    draw_architecture_diagram()
    print("All paper figures generated successfully under 'figs/'!")
