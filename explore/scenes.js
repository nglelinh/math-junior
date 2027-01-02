/* Interactive SVG Scenes for math-junior — zero raw <text>, ExploreKit.fitText + mathPill + highlightGroup */
window.EXPLORE_SCENES = {};
(function () {
  const K = window.ExploreKit;

  window.EXPLORE_SCENES["overview"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Math Junior \u2014 High School Math Map (Grades 10\u201312) & THTT" : "Math Junior — Bản đồ Toán THPT (Lớp 10–12) & THTT", L === "en" ? "Click any pillar with \u2197 to explore Calculus, 3D Oxyz Geometry, and Probability & THTT" : "Bấm vào từng trụ cột có dấu ↗ để khám phá Giải tích THPT, Không gian Oxyz và Xác suất – THTT");
    const c1 = K.card(svg, 42, 100, 274, 476, {
      accent: "#2563eb", badge: L === "en" ? "HS CALCULUS" : "GIẢI TÍCH THPT",
      title: L === "en" ? "Functions & Calculus" : "Hàm số & Giải tích",
      sub: L === "en" ? "Trig \u00b7 Derivatives \u00b7 Integrals" : "Lượng giác · Đạo hàm · Tích phân",
      formula: "∫ₐᵇ f(x)dx = F(b) - F(a)",
      targetId: "hs-calculus", go: go
    });
    K.block(svg, "limit-eps-delta", 66, 204, 104, 92, { label: L === "en" ? "Limits" : "Giới hạn", targetId: "hs-calculus", go: go });
    K.block(svg, "derivative-tangent", 188, 204, 104, 92, { label: L === "en" ? "Derivative f'(x)" : "Đạo hàm f'(x)", targetId: "hs-calculus", go: go });
    K.block(svg, "integral-riemann", 86, 338, 186, 112, { label: L === "en" ? "Integrals" : "Tích phân", targetId: "hs-calculus", go: go });
    const c2 = K.card(svg, 343, 100, 274, 476, {
      accent: "#10b981", badge: L === "en" ? "3D GEOMETRY" : "KHÔNG GIAN 3D",
      title: L === "en" ? "3D Oxyz Geometry" : "Hình học Oxyz",
      sub: L === "en" ? "Vectors \u00b7 Planes \u00b7 Spheres" : "Vector · Mặt phẳng · Mặt cầu",
      formula: "Ax + By + Cz + D = 0",
      targetId: "hs-geometry-oxyz", go: go
    });
    K.block(svg, "vector-space", 367, 204, 104, 92, { label: L === "en" ? "Oxyz Frame" : "Hệ trục Oxyz", targetId: "hs-geometry-oxyz", go: go });
    K.block(svg, "inner-product", 489, 204, 104, 92, { label: L === "en" ? "Dot Product" : "Tích vô hướng", targetId: "hs-geometry-oxyz", go: go });
    K.block(svg, "manifold-torus", 387, 338, 186, 112, { label: L === "en" ? "3D Solids" : "Khối tròn xoay", targetId: "hs-geometry-oxyz", go: go });
    const c3 = K.card(svg, 644, 100, 274, 476, {
      accent: "#7c3aed", badge: L === "en" ? "PROBABILITY & THTT" : "XÁC SUẤT & THTT",
      title: L === "en" ? "Combinatorics & THTT" : "Tổ hợp, Bayes & THTT",
      sub: L === "en" ? "C\u2099\u1d4f \u00b7 Bayes \u00b7 THTT Archive" : "Cₙᵏ · Bayes · Tạp chí THTT",
      formula: "P(A|B) = P(B|A)P(A)/P(B)",
      targetId: "hs-prob-thtt", go: go
    });
    K.block(svg, "bayes-update", 668, 204, 104, 92, { label: L === "en" ? "Bayes' Rule" : "Công thức Bayes", targetId: "hs-prob-thtt", go: go });
    K.block(svg, "bell-curve", 790, 204, 104, 92, { label: L === "en" ? "Statistics" : "Thống kê", targetId: "hs-prob-thtt", go: go });
    K.block(svg, "graph-network", 688, 338, 186, 112, { label: L === "en" ? "THTT Archive" : "Tạp chí THTT", targetId: "hs-prob-thtt", go: go });
    K.connector(svg, 316, 338, 343, 338, { arrow: true, flow: true, color: "#64748b" });
    K.connector(svg, 617, 338, 644, 338, { arrow: true, flow: true, color: "#64748b" });
    const groups = [c1, c2, c3];
    const steps = [{"ch": "46", "title": {"vi": "Giải tích Lớp 11–12", "en": "Grades 11–12 Calculus"}, "desc": {"vi": "Khảo sát hàm số qua $f'(x)$ và tính diện tích, thể tích bằng tích phân xác định.", "en": "Analyze curves via $f'(x)$ and compute areas & volumes with definite integrals."}}, {"ch": "54", "title": {"vi": "Hình học Không gian Oxyz", "en": "3D Oxyz Geometry"}, "desc": {"vi": "Tọa độ hóa hình học 3D bằng tích vô hướng và tích có hướng.", "en": "Coordinatize 3D solids using dot products and cross products."}}, {"ch": "57", "title": {"vi": "Xác suất & Tạp chí THTT", "en": "Probability & THTT"}, "desc": {"vi": "Xác suất có điều kiện, công thức Bayes và kho bài toán THTT từ năm 1964.", "en": "Conditional probability, Bayes' rule, and THTT problem archives since 1964."}}];
    return { steps: steps, onStep: function (i) { K.highlightGroup(groups, i); } };
  };

  window.EXPLORE_SCENES["hs-calculus"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Functions, Trigonometry & HS Calculus" : "Hàm số, Lượng giác & Giải tích THPT", L === "en" ? "Progression from elementary functions to derivatives and definite integrals" : "Chuỗi tiến hóa từ hàm số cơ bản đến khảo sát biến thiên và tích phân");
    const g1 = K.card(svg, 42, 106, 420, 368, {
      accent: "#0ea5e9", badge: L === "en" ? "GRADE 11" : "LỚP 11",
      title: L === "en" ? "Trig & Limits" : "Lượng giác & Giới hạn",
      sub: L === "en" ? "sin/cos \u00b7 Sequences \u00b7 lim" : "sin/cos · Dãy số · lim",
      formula: "sin²x + cos²x = 1"
    });
    K.block(svg, "fourier-wave", 162, 238, 180, 128, { label: L === "en" ? "Trig Waves" : "Sóng lượng giác" });
    K.connector(svg, 462, 290, 498, 290, { arrow: true, flow: true, color: "#0ea5e9" });
    const g2 = K.card(svg, 498, 106, 420, 368, {
      accent: "#2563eb", badge: L === "en" ? "GRADE 12" : "LỚP 12",
      title: L === "en" ? "Derivatives & Integrals \u2197" : "Đạo hàm & Tích phân ↗",
      sub: L === "en" ? "Extrema \u00b7 Asymptotes \u00b7 Area" : "Cực trị · Tiệm cận · Diện tích",
      formula: "F'(x) = f(x)", targetId: "deriv-integral", go: go
    });
    K.block(svg, "integral-riemann", 618, 238, 180, 128, { label: L === "en" ? "Definite Integral" : "Tích phân xác định", targetId: "deriv-integral", go: go });
    K.mathPill(svg, 200, 528, 560, "f'(x₀) = lim (f(x₀+h)-f(x₀))/h  ·  ∫ₐᵇ f(x)dx = F(b)-F(a)", { accent: "#2563eb" });
    const groups = [g1, g2];
    const steps = [{"ch": "40", "title": {"vi": "Lượng giác & Dãy số", "en": "Trig & Sequences"}, "desc": {"vi": "Nền tảng hàm tuần hoàn, cấp số cộng/nhân và giới hạn $\\lim_{x\\to x_0} f(x)$.", "en": "Periodic functions, arithmetic/geometric sequences, and limits."}}, {"ch": "46", "title": {"vi": "Đạo hàm & Tích phân", "en": "Derivatives & Integrals"}, "desc": {"vi": "Bấm vào thẻ Đạo hàm & Tích phân để xem quy trình khảo sát và tính thể tích.", "en": "Click Derivatives & Integrals to inspect curve sketching and volumes."}}];
    return { steps: steps, onStep: function (i) { K.highlightGroup(groups, i); } };
  };

  window.EXPLORE_SCENES["hs-geometry-oxyz"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "3D Geometry & Oxyz Coordinates" : "Hình học Không gian & Hệ tọa độ Oxyz", L === "en" ? "Two complementary views: synthetic 3D solids and vector coordinates" : "Hai góc nhìn bổ trợ nhau: hình học tổng hợp 3D và đại số vector");
    const g1 = K.card(svg, 42, 106, 420, 368, {
      accent: "#10b981", badge: L === "en" ? "SYNTHETIC 3D" : "TỔNG HỢP 3D",
      title: L === "en" ? "Polyhedra & Solids" : "Khối đa diện & Tròn xoay",
      sub: L === "en" ? "Pyramids \u00b7 Prisms \u00b7 Cones" : "Chóp · Lăng trụ · Nón · Trụ",
      formula: "V = ⅓·B·h"
    });
    K.block(svg, "manifold-torus", 162, 238, 180, 128, { label: L === "en" ? "3D Solids" : "Hình không gian" });
    K.connector(svg, 462, 290, 498, 290, { arrow: true, flow: true, color: "#10b981" });
    const g2 = K.card(svg, 498, 106, 420, 368, {
      accent: "#0ea5e9", badge: L === "en" ? "COORDINATES" : "TỌA ĐỘ HÓA",
      title: L === "en" ? "Vectors & Planes Oxyz \u2197" : "Vector & Mặt phẳng Oxyz ↗",
      sub: L === "en" ? "Dot & Cross products" : "Tích vô hướng · Có hướng",
      formula: "n = [u, v]", targetId: "oxyz-vectors", go: go
    });
    K.block(svg, "vector-space", 618, 238, 180, 128, { label: L === "en" ? "Oxyz Coordinates" : "Hệ trục Oxyz", targetId: "oxyz-vectors", go: go });
    K.mathPill(svg, 200, 528, 560, "d(M,(P)) = |Ax₀+By₀+Cz₀+D| / √(A²+B²+C²)", { accent: "#10b981" });
    const groups = [g1, g2];
    const steps = [{"ch": "54", "title": {"vi": "Hình học tổng hợp", "en": "Synthetic 3D"}, "desc": {"vi": "Chứng minh đường vuông góc mặt và tính thể tích $V=\\frac{1}{3}Bh$.", "en": "Prove line-plane perpendicularity and compute volumes $V=\\frac{1}{3}Bh$."}}, {"ch": "54", "title": {"vi": "Hệ tọa độ Oxyz", "en": "Oxyz Method"}, "desc": {"vi": "Bấm vào thẻ Oxyz để xem cách quy góc và khoảng cách về công thức vector.", "en": "Click Oxyz to see how 3D angles and distances reduce to vector formulas."}}];
    return { steps: steps, onStep: function (i) { K.highlightGroup(groups, i); } };
  };

  window.EXPLORE_SCENES["hs-prob-thtt"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Combinatorics, Probability & THTT" : "Tổ hợp, Xác suất & Tạp chí THTT", L === "en" ? "From counting rules to Bayesian updates and THTT problem solving" : "Từ quy tắc đếm cơ bản đến suy luận Bayes và kho bài toán THTT");
    const g1 = K.card(svg, 42, 106, 420, 368, {
      accent: "#7c3aed", badge: L === "en" ? "GRADE 12 PROB" : "XÁC SUẤT 12",
      title: L === "en" ? "Trees & Bayes \u2197" : "Sơ đồ cây & Bayes ↗",
      sub: L === "en" ? "Total prob \u00b7 Conditional" : "Toàn phần · Có điều kiện",
      formula: "P(A|B) = P(A∩B)/P(B)", targetId: "bayes-combinatorics", go: go
    });
    K.block(svg, "bayes-update", 162, 238, 180, 128, { label: L === "en" ? "Bayes Update" : "Cập nhật Bayes", targetId: "bayes-combinatorics", go: go });
    K.connector(svg, 462, 290, 498, 290, { arrow: true, flow: true, color: "#7c3aed" });
    const g2 = K.card(svg, 498, 106, 420, 368, {
      accent: "#f59e0b", badge: L === "en" ? "SINCE 1964" : "TẠP CHÍ TỪ 1964",
      title: L === "en" ? "THTT Magazine" : "Toán học & Tuổi trẻ",
      sub: L === "en" ? "Problem corner \u00b7 Essays" : "Đề ra kỳ này · Chuyên đề",
      formula: "THTT (1964–nay)"
    });
    K.block(svg, "graph-network", 618, 238, 180, 128, { label: L === "en" ? "Digitized THTT" : "Kho THTT số hóa" });
    K.mathPill(svg, 200, 528, 560, "Cₙᵏ = n! / (k!(n-k)!)  ·  P(A|B) = P(B|A)P(A)/P(B)", { accent: "#7c3aed" });
    const groups = [g1, g2];
    const steps = [{"ch": "57", "title": {"vi": "Xác suất có điều kiện", "en": "Conditional Probability"}, "desc": {"vi": "Bấm vào thẻ Sơ đồ cây & Bayes để xem quy trình 3 bước tính xác suất hậu nghiệm.", "en": "Click Trees & Bayes to see the 3-step posterior probability workflow."}}, {"ch": "thtt", "title": {"vi": "Kho Tạp chí THTT", "en": "THTT Archive"}, "desc": {"vi": "Đọc lại các chuyên đề bất đẳng thức, phương trình hàm và hình học từ THTT.", "en": "Read classic inequalities, functional equations, and geometry essays from THTT."}}];
    return { steps: steps, onStep: function (i) { K.highlightGroup(groups, i); } };
  };

  window.EXPLORE_SCENES["deriv-integral"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Curve Sketching & Definite Integrals" : "Khảo sát Hàm số & Tích phân xác định", L === "en" ? "3 steps to master Grade 12 Calculus problems" : "3 bước làm chủ hoàn toàn bài toán Giải tích Lớp 12");
    const s1 = K.card(svg, 42, 112, 274, 346, {
      accent: "#2563eb", badge: L === "en" ? "STEP 1" : "BƯỚC 1",
      title: L === "en" ? "Derivative f'(x)" : "Đạo hàm f'(x)",
      sub: L === "en" ? "Sign chart & extrema" : "Xét dấu & tìm cực trị",
      formula: "f'(x) = 0"
    });
    K.block(svg, "derivative-tangent", 89, 244, 180, 120, { label: L === "en" ? "Tangent & Extrema" : "Tiếp tuyến & Cực trị" });
    K.connector(svg, 316, 285, 343, 285, { arrow: true, flow: true, color: "#2563eb" });
    const s2 = K.card(svg, 343, 112, 274, 346, {
      accent: "#0ea5e9", badge: L === "en" ? "STEP 2" : "BƯỚC 2",
      title: L === "en" ? "Antiderivative F(x)" : "Nguyên hàm F(x)",
      sub: L === "en" ? "Substitution \u00b7 By parts" : "Đổi biến · Từng phần",
      formula: "∫ f(x)dx = F(x)+C"
    });
    K.block(svg, "taylor-series", 390, 244, 180, 120, { label: L === "en" ? "Antiderivatives" : "Họ nguyên hàm" });
    K.connector(svg, 617, 285, 644, 285, { arrow: true, flow: true, color: "#0ea5e9" });
    const s3 = K.card(svg, 644, 112, 274, 346, {
      accent: "#10b981", badge: L === "en" ? "STEP 3" : "BƯỚC 3",
      title: L === "en" ? "Area & Volume" : "Diện tích & Thể tích",
      sub: L === "en" ? "Newton\u2013Leibniz on [a,b]" : "Newton–Leibniz trên [a,b]",
      formula: "V = π∫ₐᵇ f²(x)dx"
    });
    K.block(svg, "integral-riemann", 691, 244, 180, 120, { label: L === "en" ? "Definite Integral" : "Tích phân xác định" });
    K.mathPill(svg, 200, 524, 560, "f'(x) = 0 (Cực trị)  ↔  ∫ₐᵇ f(x)dx = F(b) - F(a)", { accent: "#2563eb" });
    const groups = [s1, s2, s3];
    const steps = [{"ch": "46", "title": {"vi": "Khảo sát bằng f'(x)", "en": "Analyze via f'(x)"}, "desc": {"vi": "Tìm miền xác định, đạo hàm $f'(x)$, tiệm cận và bảng biến thiên.", "en": "Find domain, $f'(x)$, asymptotes, and monotonicity table."}}, {"ch": "50", "title": {"vi": "Tìm nguyên hàm", "en": "Find Antiderivative"}, "desc": {"vi": "Dùng bảng nguyên hàm cơ bản, đổi biến số $u=g(x)$ hoặc tích phân từng phần.", "en": "Use standard tables, $u$-substitution, or integration by parts."}}, {"ch": "50", "title": {"vi": "Ứng dụng hình học", "en": "Geometric Applications"}, "desc": {"vi": "Thay cận $[a,b]$ để tính diện tích hình phẳng và thể tích khối tròn xoay.", "en": "Evaluate on $[a,b]$ for planar areas and solids of revolution."}}];
    return { steps: steps, onStep: function (i) { K.highlightGroup(groups, i); } };
  };

  window.EXPLORE_SCENES["oxyz-vectors"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    K.initStage(svg);
    K.header(svg, L === "en" ? "3D Coordinate Method in Oxyz" : "Quy trình Tọa độ hóa Hình không gian Oxyz", L === "en" ? "Turn 3D angle and distance problems into clean vector operations" : "Chuyển mọi bài toán góc & khoảng cách 3D thành phép toán vector");
    const s1 = K.card(svg, 42, 112, 274, 346, {
      accent: "#10b981", badge: L === "en" ? "STEP 1" : "BƯỚC 1",
      title: L === "en" ? "Place Oxyz Frame" : "Chọn gốc & trục Oxyz",
      sub: L === "en" ? "Align with orthogonal edges" : "Tận dụng 3 cạnh vuông góc",
      formula: "A(x, y, z)"
    });
    K.block(svg, "vector-space", 89, 244, 180, 120, { label: L === "en" ? "Coordinate Frame" : "Gắn hệ trục" });
    K.connector(svg, 316, 285, 343, 285, { arrow: true, flow: true, color: "#10b981" });
    const s2 = K.card(svg, 343, 112, 274, 346, {
      accent: "#0ea5e9", badge: L === "en" ? "STEP 2" : "BƯỚC 2",
      title: L === "en" ? "Compute Normal n" : "Lập pháp tuyến n",
      sub: L === "en" ? "Cross product of edges" : "Tích có hướng hai vector",
      formula: "n = [AB, AC]"
    });
    K.block(svg, "inner-product", 390, 244, 180, 120, { label: L === "en" ? "Cross Product" : "Tích có hướng" });
    K.connector(svg, 617, 285, 644, 285, { arrow: true, flow: true, color: "#0ea5e9" });
    const s3 = K.card(svg, 644, 112, 274, 346, {
      accent: "#6366f1", badge: L === "en" ? "STEP 3" : "BƯỚC 3",
      title: L === "en" ? "Angle & Distance" : "Tính góc & khoảng cách",
      sub: L === "en" ? "Standard metric formula" : "Áp dụng công thức chuẩn",
      formula: "d(M,(P))"
    });
    K.block(svg, "matrix-grid", 691, 244, 180, 120, { label: L === "en" ? "Exact Result" : "Kết quả đại số" });
    K.mathPill(svg, 200, 524, 560, "n = [u, v]  ·  cos φ = |n₁·n₂| / (|n₁||n₂|)", { accent: "#10b981" });
    const groups = [s1, s2, s3];
    const steps = [{"ch": "54", "title": {"vi": "Gắn hệ trục Oxyz", "en": "Attach Oxyz"}, "desc": {"vi": "Đặt gốc $O$ tại chân đường cao có sẵn góc vuông để tọa độ các đỉnh tối giản.", "en": "Place origin $O$ at an orthogonal vertex so coordinates stay minimal."}}, {"ch": "54", "title": {"vi": "Dựng vector pháp tuyến", "en": "Build Normal Vector"}, "desc": {"vi": "Tính $\\vec{n}=[\\overrightarrow{AB},\\overrightarrow{AC}]$ để viết phương trình mặt phẳng.", "en": "Compute $\\vec{n}=\\overrightarrow{AB}\\times\\overrightarrow{AC}$ for the plane equation."}}, {"ch": "54", "title": {"vi": "Tính góc & khoảng cách", "en": "Compute Metrics"}, "desc": {"vi": "Thay trực tiếp vào công thức khoảng cách điểm–mặt phẳng và góc giữa hai mặt.", "en": "Plug directly into point-plane distance and dihedral angle formulas."}}];
    return { steps: steps, onStep: function (i) { K.highlightGroup(groups, i); } };
  };

  window.EXPLORE_SCENES["bayes-combinatorics"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Bayesian Reasoning Workflow" : "Quy trình Suy luận Xác suất theo Công thức Bayes", L === "en" ? "3 foolproof steps for conditional probability & Bayes problems" : "3 bước không bao giờ nhầm khi giải bài toán xác suất có điều kiện");
    const s1 = K.card(svg, 42, 112, 274, 346, {
      accent: "#7c3aed", badge: L === "en" ? "STEP 1" : "BƯỚC 1",
      title: L === "en" ? "Prior P(A)" : "Tiên nghiệm P(A)",
      sub: L === "en" ? "Initial base rate" : "Tỉ lệ nền ban đầu",
      formula: "P(A) + P(Ā) = 1"
    });
    K.block(svg, "venn-sets", 89, 244, 180, 120, { label: L === "en" ? "Sample Partition" : "Phân hoạch mẫu" });
    K.connector(svg, 316, 285, 343, 285, { arrow: true, flow: true, color: "#7c3aed" });
    const s2 = K.card(svg, 343, 112, 274, 346, {
      accent: "#2563eb", badge: L === "en" ? "STEP 2" : "BƯỚC 2",
      title: L === "en" ? "Likelihood P(B|A)" : "Khả năng P(B|A)",
      sub: L === "en" ? "Sensitivity & false pos" : "Độ nhạy & dương giả",
      formula: "P(B) = Σ P(Aᵢ)P(B|Aᵢ)"
    });
    K.block(svg, "binary-tree", 390, 244, 180, 120, { label: L === "en" ? "Probability Tree" : "Sơ đồ cây" });
    K.connector(svg, 617, 285, 644, 285, { arrow: true, flow: true, color: "#2563eb" });
    const s3 = K.card(svg, 644, 112, 274, 346, {
      accent: "#10b981", badge: L === "en" ? "STEP 3" : "BƯỚC 3",
      title: L === "en" ? "Posterior P(A|B)" : "Hậu nghiệm P(A|B)",
      sub: L === "en" ? "Updated after evidence" : "Cập nhật sau bằng chứng",
      formula: "P(A|B) = P(A∩B)/P(B)"
    });
    K.block(svg, "bayes-update", 691, 244, 180, 120, { label: L === "en" ? "Bayes Posterior" : "Cập nhật Bayes" });
    K.mathPill(svg, 200, 524, 560, "P(A|B) = P(A)·P(B|A) / [P(A)P(B|A) + P(Ā)P(B|Ā)]", { accent: "#7c3aed" });
    const groups = [s1, s2, s3];
    const steps = [{"ch": "57", "title": {"vi": "Xác định tiên nghiệm", "en": "Identify Prior"}, "desc": {"vi": "Tách không gian mẫu thành các biến cố xung khắc $A$ và $\\bar{A}$.", "en": "Partition the sample space into mutually exclusive hypotheses $A$ and $\\bar{A}$."}}, {"ch": "57", "title": {"vi": "Tính xác suất toàn phần", "en": "Total Probability"}, "desc": {"vi": "Cộng xác suất mọi nhánh dẫn tới kết quả quan sát $B$.", "en": "Sum all tree branches leading to the observed evidence $B$."}}, {"ch": "57", "title": {"vi": "Chia theo Bayes", "en": "Bayes Division"}, "desc": {"vi": "Lấy nhánh thuận lợi $P(A)P(B\\mid A)$ chia cho $P(B)$ để thu được $P(A\\mid B)$.", "en": "Divide the favorable branch $P(A)P(B\\mid A)$ by $P(B)$ for $P(A\\mid B)$."}}];
    return { steps: steps, onStep: function (i) { K.highlightGroup(groups, i); } };
  };

  if (window.CourseExplorer && typeof window.CourseExplorer.init === "function") {
    window.CourseExplorer.init(window.EXPLORE_CONFIG || {});
  }
})();
