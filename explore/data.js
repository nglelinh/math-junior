/* Bilingual Course Explorer Data for math-junior */
window.EXPLORE_CHAPTERS = {
  "34": {
    "vi": "Mệnh đề, Tập hợp & Bất phương trình (Lớp 10)",
    "en": "Logic, Sets & Inequalities (Grade 10)"
  },
  "40": {
    "vi": "Lượng giác, Dãy số & Cấp số (Lớp 11)",
    "en": "Trigonometry & Sequences (Grade 11)"
  },
  "46": {
    "vi": "Đạo hàm, Khảo sát Hàm số & Cực trị (Lớp 12)",
    "en": "Derivatives, Curve Sketching & Extrema (Grade 12)"
  },
  "50": {
    "vi": "Nguyên hàm, Tích phân & Ứng dụng",
    "en": "Antiderivatives, Integrals & Applications"
  },
  "54": {
    "vi": "Hình học Không gian & Hệ tọa độ Oxyz",
    "en": "3D Solid Geometry & Oxyz Coordinates"
  },
  "57": {
    "vi": "Tổ hợp, Xác suất & Thống kê THPT",
    "en": "Combinatorics, Probability & Statistics"
  },
  "thtt": {
    "vi": "Tạp chí Toán học và Tuổi trẻ (THTT)",
    "en": "Toán học & Tuổi trẻ Magazine",
    "url": "../thtt/"
  }
};

window.EXPLORE_NODES = {
  "overview": {
    "id": "overview",
    "level": 1,
    "parent": null,
    "scene": "overview",
    "children": [
      "hs-calculus",
      "hs-geometry-oxyz",
      "hs-prob-thtt"
    ],
    "rel": [],
    "chapters": [
      "34",
      "40",
      "46",
      "50",
      "54",
      "57",
      "thtt"
    ],
    "title": {
      "vi": "Bản đồ Toán THPT (Lớp 10–12) & THTT",
      "en": "High School Math Map (Grades 10–12) & THTT"
    },
    "lead": {
      "vi": "Hệ thống kiến thức Toán THPT theo Chương trình GDPT 2018 kết hợp kho Tạp chí Toán học và Tuổi trẻ từ 1964.",
      "en": "Upper-secondary mathematics (Grades 10–12) aligned with Vietnam's 2018 curriculum plus Toán học & Tuổi trẻ archives."
    },
    "what": {
      "vi": "Gồm 24 chương từ Lớp 10 đến Lớp 12 (Hàm số, Giải tích, Lượng giác, Không gian Oxyz, Xác suất–Thống kê) cùng kho THTT số hóa.",
      "en": "24 chapters across Grades 10–12 (Functions, Calculus, Trigonometry, 3D Oxyz, Probability & Statistics) plus digitized THTT issues."
    },
    "how": {
      "vi": "Bấm vào 3 trụ cột có dấu ↗ để phóng sâu vào cơ chế Đạo hàm–Tích phân, Hình tọa độ Oxyz và Xác suất có điều kiện.",
      "en": "Click any pillar with ↗ to zoom into Calculus, 3D Oxyz geometry, and conditional probability."
    },
    "why": {
      "vi": "Nhìn rõ mối liên kết giữa Đại số–Giải tích, Hình học tọa độ và Xác suất giúp làm chủ kỳ thi tốt nghiệp THPT & đánh giá năng lực.",
      "en": "Seeing how Calculus, 3D coordinates, and Probability reinforce each other is key for national exams and university prep."
    },
    "specs": [
      [
        {
          "vi": "Chương trình",
          "en": "Curriculum"
        },
        {
          "vi": "Lớp 10–12 theo CT GDPT 2018 (24 chương)",
          "en": "Grades 10–12 (2018 curriculum, 24 chapters)"
        }
      ],
      [
        {
          "vi": "Trụ cột",
          "en": "Pillars"
        },
        {
          "vi": "Giải tích ($f', \\int$) · Không gian $Oxyz$ · Xác suất & THTT",
          "en": "Calculus ($f', \\int$) · 3D $Oxyz$ · Probability & THTT"
        }
      ],
      [
        {
          "vi": "Tạp chí",
          "en": "Magazine"
        },
        {
          "vi": "Toán học và Tuổi trẻ (từ 1964)",
          "en": "Toán học & Tuổi trẻ (since 1964)"
        }
      ]
    ],
    "fact": {
      "vi": "Tài liệu Lớp 1–9 nằm tại math-lover, còn đề thi HSG Quốc gia VMO được liên kết trực tiếp sang math-vmo.",
      "en": "Grades 1–9 live on math-lover, while national VMO olympiad papers link directly to math-vmo."
    }
  },
  "hs-calculus": {
    "id": "hs-calculus",
    "level": 2,
    "parent": "overview",
    "scene": "hs-calculus",
    "children": [
      "deriv-integral"
    ],
    "rel": [
      "hs-geometry-oxyz"
    ],
    "chapters": [
      "40",
      "46",
      "50"
    ],
    "title": {
      "vi": "Hàm số, Lượng giác & Giải tích THPT",
      "en": "Functions, Trigonometry & High-School Calculus"
    },
    "lead": {
      "vi": "Từ hàm lượng giác, mũ–logarit, giới hạn đến đạo hàm khảo sát cực trị và tích phân tính diện tích–thể tích.",
      "en": "From trigonometry, exponentials/logs, and limits to derivatives, curve sketching, and definite integrals."
    },
    "what": {
      "vi": "Cung cấp bộ công cụ khảo sát biến thiên $f'(x)$, tiệm cận, nguyên hàm và công thức Newton–Leibniz $\\int_a^b f(x)\\,dx = F(b)-F(a)$.",
      "en": "Covers monotonicity via $f'(x)$, asymptotes, antiderivatives, and Newton–Leibniz $\\int_a^b f(x)\\,dx = F(b)-F(a)$."
    },
    "how": {
      "vi": "Lập bảng biến thiên từ dấu của $f'(x)$ và chuyển bài toán hình phẳng sang tích phân xác định.",
      "en": "Read extrema from the sign chart of $f'(x)$ and translate planar areas/volumes into definite integrals."
    },
    "why": {
      "vi": "Giải tích chiếm tỉ trọng lớn nhất trong Toán 12 và là ngôn ngữ chung của Vật lý, Kinh tế và AI.",
      "en": "Calculus dominates Grade 12 math and is the shared language of physics, economics, and AI."
    },
    "specs": [
      [
        {
          "vi": "Đạo hàm",
          "en": "Derivative"
        },
        {
          "vi": "$f'(x_0) = \\lim_{h\\to 0}\\frac{f(x_0+h)-f(x_0)}{h}$",
          "en": "$f'(x_0) = \\lim_{h\\to 0}\\frac{f(x_0+h)-f(x_0)}{h}$"
        }
      ],
      [
        {
          "vi": "Tích phân",
          "en": "Integral"
        },
        {
          "vi": "$\\int_a^b f(x)\\,dx = F(b) - F(a)$",
          "en": "$\\int_a^b f(x)\\,dx = F(b) - F(a)$"
        }
      ]
    ],
    "fact": {
      "vi": "Định lý cơ bản của Giải tích nối hai bài toán tưởng như tách biệt: tiếp tuyến và diện tích.",
      "en": "The Fundamental Theorem of Calculus unites two seemingly separate problems: tangents and areas."
    }
  },
  "hs-geometry-oxyz": {
    "id": "hs-geometry-oxyz",
    "level": 2,
    "parent": "overview",
    "scene": "hs-geometry-oxyz",
    "children": [
      "oxyz-vectors"
    ],
    "rel": [
      "hs-calculus"
    ],
    "chapters": [
      "54"
    ],
    "title": {
      "vi": "Hình học Không gian & Tọa độ Oxyz",
      "en": "3D Solid Geometry & Oxyz Coordinates"
    },
    "lead": {
      "vi": "Kết hợp hình học tổng hợp 3D (góc, khoảng cách, thể tích) với phương pháp tọa độ vector $Oxyz$.",
      "en": "Combine synthetic 3D geometry (angles, distances, volumes) with $Oxyz$ vector coordinates."
    },
    "what": {
      "vi": "Bao gồm quan hệ song song–vuông góc trong không gian, thể tích khối chóp $V=\\frac{1}{3}Bh$, phương trình mặt phẳng, đường thẳng và mặt cầu.",
      "en": "Covers 3D parallelism/perpendicularity, pyramid volume $V=\\frac{1}{3}Bh$, planes, lines, and spheres in $Oxyz$."
    },
    "how": {
      "vi": "Gắn hệ trục tọa độ $Oxyz$ để chuyển bài toán khoảng cách, góc giữa hai mặt phẳng thành tích vô hướng và tích có hướng.",
      "en": "Attach an $Oxyz$ frame to convert 3D angles and distances into dot products and cross products."
    },
    "why": {
      "vi": "Phương pháp tọa độ hóa biến những bài hình không gian khó thành tính toán đại số chắc chắn.",
      "en": "Coordinate methods turn tricky 3D synthetic problems into reliable algebraic calculations."
    },
    "specs": [
      [
        {
          "vi": "Mặt phẳng",
          "en": "Plane"
        },
        {
          "vi": "$Ax+By+Cz+D=0$, pháp tuyến $\\vec{n}=(A,B,C)$",
          "en": "$Ax+By+Cz+D=0$, normal $\\vec{n}=(A,B,C)$"
        }
      ],
      [
        {
          "vi": "Khoảng cách",
          "en": "Distance"
        },
        {
          "vi": "$d(M,(P))=\\frac{|Ax_0+By_0+Cz_0+D|}{\\sqrt{A^2+B^2+C^2}}$",
          "en": "$d(M,(P))=\\frac{|Ax_0+By_0+Cz_0+D|}{\\sqrt{A^2+B^2+C^2}}$"
        }
      ]
    ],
    "fact": {
      "vi": "Tích có hướng $[\\vec{u},\\vec{v}]$ vừa cho vector pháp tuyến vừa cho diện tích hình bình hành tạo bởi $\\vec{u},\\vec{v}$.",
      "en": "The cross product $\\vec{u}\\times\\vec{v}$ gives both the normal vector and the parallelogram area."
    }
  },
  "hs-prob-thtt": {
    "id": "hs-prob-thtt",
    "level": 2,
    "parent": "overview",
    "scene": "hs-prob-thtt",
    "children": [
      "bayes-combinatorics"
    ],
    "rel": [
      "hs-calculus"
    ],
    "chapters": [
      "34",
      "57",
      "thtt"
    ],
    "title": {
      "vi": "Tổ hợp, Xác suất & Tạp chí THTT",
      "en": "Combinatorics, Probability & THTT Archive"
    },
    "lead": {
      "vi": "Quy tắc đếm, xác suất có điều kiện, công thức Bayes và kho bài toán chọn lọc từ Tạp chí Toán học và Tuổi trẻ.",
      "en": "Counting principles, conditional probability, Bayes' rule, and curated problems from Toán học & Tuổi trẻ."
    },
    "what": {
      "vi": "Gồm hoán vị, chỉnh hợp, tổ hợp $C_n^k$, nhị thức Newton, xác suất toàn phần–Bayes (mới nhấn mạnh trong CT 2018) và chuyên mục THTT.",
      "en": "Covers permutations, combinations $C_n^k$, Binomial Theorem, total probability & Bayes (highlighted in 2018 curriculum), and THTT."
    },
    "how": {
      "vi": "Dùng sơ đồ cây xác suất để tách không gian mẫu và rèn kỹ thuật giải toán nâng cao qua các số THTT.",
      "en": "Use probability trees to partition sample spaces and sharpen problem solving with THTT back issues."
    },
    "why": {
      "vi": "Xác suất–Thống kê và tư duy tổ hợp là nền tảng trực tiếp của Khoa học dữ liệu và Trí tuệ nhân tạo.",
      "en": "Probability, statistics, and combinatorics feed directly into Data Science and AI."
    },
    "specs": [
      [
        {
          "vi": "Tổ hợp",
          "en": "Combinations"
        },
        {
          "vi": "$C_n^k = \\frac{n!}{k!(n-k)!}$",
          "en": "$C_n^k = \\frac{n!}{k!(n-k)!}$"
        }
      ],
      [
        {
          "vi": "Bayes",
          "en": "Bayes' rule"
        },
        {
          "vi": "$P(A\\mid B) = \\frac{P(B\\mid A)P(A)}{P(B)}$",
          "en": "$P(A\\mid B) = \\frac{P(B\\mid A)P(A)}{P(B)}$"
        }
      ]
    ],
    "fact": {
      "vi": "Tạp chí Toán học và Tuổi trẻ ra đời năm 1964 và đã đồng hành cùng nhiều thế hệ học sinh yêu toán Việt Nam.",
      "en": "Toán học & Tuổi trẻ has been published continuously since 1964 for generations of Vietnamese math students."
    }
  },
  "deriv-integral": {
    "id": "deriv-integral",
    "level": 3,
    "parent": "hs-calculus",
    "scene": "deriv-integral",
    "children": [],
    "rel": [
      "oxyz-vectors"
    ],
    "chapters": [
      "46",
      "50"
    ],
    "title": {
      "vi": "Vòng tuần hoàn Đạo hàm & Tích phân",
      "en": "The Derivative & Integral Cycle"
    },
    "lead": {
      "vi": "Khảo sát cực trị bằng $f'(x)=0$ và tính diện tích/thể tích tròn xoay bằng tích phân xác định.",
      "en": "Find extrema via $f'(x)=0$ and compute areas/volumes of revolution via definite integrals."
    },
    "what": {
      "vi": "Kết nối ý nghĩa hình học của đạo hàm (hệ số góc tiếp tuyến) với tích phân (diện tích có dấu dưới đường cong).",
      "en": "Connects the geometric meaning of derivative (tangent slope) with integral (signed area under a curve)."
    },
    "how": {
      "vi": "Tính $f'(x)$ → lập bảng biến thiên → tìm nguyên hàm $F(x)$ → áp dụng $F(b)-F(a)$.",
      "en": "Differentiate $f'(x)$ → build sign table → find antiderivative $F(x)$ → evaluate $F(b)-F(a)$."
    },
    "why": {
      "vi": "Hiểu mối quan hệ ngược nhau giữa đạo hàm và tích phân giúp tránh học vẹt công thức.",
      "en": "Understanding differentiation and integration as inverses eliminates rote memorization."
    },
    "specs": [
      [
        {
          "vi": "Diện tích phẳng",
          "en": "Planar area"
        },
        {
          "vi": "$S = \\int_a^b |f(x)-g(x)|\\,dx$",
          "en": "$S = \\int_a^b |f(x)-g(x)|\\,dx$"
        }
      ],
      [
        {
          "vi": "Thể tích tròn xoay",
          "en": "Volume of rev."
        },
        {
          "vi": "$V = \\pi \\int_a^b [f(x)]^2\\,dx$",
          "en": "$V = \\pi \\int_a^b [f(x)]^2\\,dx$"
        }
      ]
    ],
    "fact": {
      "vi": "Khi $f'(x)$ đổi dấu từ dương sang âm qua $x_0$, hàm số đạt cực đại tại $x_0$.",
      "en": "When $f'(x)$ changes sign from positive to negative across $x_0$, $f$ has a local maximum at $x_0$."
    }
  },
  "oxyz-vectors": {
    "id": "oxyz-vectors",
    "level": 3,
    "parent": "hs-geometry-oxyz",
    "scene": "oxyz-vectors",
    "children": [],
    "rel": [
      "deriv-integral"
    ],
    "chapters": [
      "54"
    ],
    "title": {
      "vi": "Vector, Mặt phẳng & Đường thẳng trong Oxyz",
      "en": "Vectors, Planes & Lines in Oxyz"
    },
    "lead": {
      "vi": "Tọa độ hóa không gian 3 chiều bằng tích vô hướng và tích có hướng.",
      "en": "Coordinatize 3D space using dot products and cross products."
    },
    "what": {
      "vi": "Biểu diễn điểm, vector chỉ phương $\\vec{u}$, pháp tuyến $\\vec{n}$ và vị trí tương đối giữa đường thẳng, mặt phẳng, mặt cầu.",
      "en": "Represents points, direction vectors $\\vec{u}$, normal vectors $\\vec{n}$, and relative positions of lines, planes, and spheres."
    },
    "how": {
      "vi": "Dùng $\\vec{u}\\cdot\\vec{v}=0$ để kiểm tra vuông góc và $[\\vec{u},\\vec{v}]$ để dựng pháp tuyến mặt phẳng.",
      "en": "Use $\\vec{u}\\cdot\\vec{v}=0$ for perpendicularity and $\\vec{u}\\times\\vec{v}$ to construct plane normals."
    },
    "why": {
      "vi": "Là nền tảng hình học tuyến tính cho Đồ họa máy tính, Robot học và Đại số tuyến tính đại học.",
      "en": "Forms the linear-geometry foundation for Computer Graphics, Robotics, and university Linear Algebra."
    },
    "specs": [
      [
        {
          "vi": "Góc hai mặt phẳng",
          "en": "Dihedral angle"
        },
        {
          "vi": "$\\cos\\varphi = \\frac{|\\vec{n}_1\\cdot\\vec{n}_2|}{|\\vec{n}_1|\\,|\\vec{n}_2|}$",
          "en": "$\\cos\\varphi = \\frac{|\\vec{n}_1\\cdot\\vec{n}_2|}{|\\vec{n}_1|\\,|\\vec{n}_2|}$"
        }
      ],
      [
        {
          "vi": "Mặt cầu",
          "en": "Sphere"
        },
        {
          "vi": "$(x-a)^2+(y-b)^2+(z-c)^2=R^2$",
          "en": "$(x-a)^2+(y-b)^2+(z-c)^2=R^2$"
        }
      ]
    ],
    "fact": {
      "vi": "Thể tích tứ diện $ABCD$ tính nhanh bằng $V = \\frac{1}{6}|[\\overrightarrow{AB},\\overrightarrow{AC}]\\cdot\\overrightarrow{AD}|$.",
      "en": "Tetrahedron volume $ABCD$ is directly $V = \\frac{1}{6}|(\\overrightarrow{AB}\\times\\overrightarrow{AC})\\cdot\\overrightarrow{AD}|$."
    }
  },
  "bayes-combinatorics": {
    "id": "bayes-combinatorics",
    "level": 3,
    "parent": "hs-prob-thtt",
    "scene": "bayes-combinatorics",
    "children": [],
    "rel": [
      "deriv-integral"
    ],
    "chapters": [
      "57"
    ],
    "title": {
      "vi": "Sơ đồ cây & Công thức Bayes",
      "en": "Probability Trees & Bayes' Rule"
    },
    "lead": {
      "vi": "Cập nhật xác suất khi có thêm thông tin mới — trọng tâm hiện đại của Toán 12 CT 2018.",
      "en": "Update probabilities given new evidence — a modern highlight of Vietnam's Grade 12 curriculum."
    },
    "what": {
      "vi": "Tính xác suất có điều kiện $P(A\\mid B)$, công thức xác suất toàn phần và suy luận ngược theo Bayes.",
      "en": "Computes conditional probability $P(A\\mid B)$, law of total probability, and inverse Bayesian inference."
    },
    "how": {
      "vi": "Vẽ cây phân nhánh theo biến cố $A$ và $\\bar{A}$, nhân dọc theo nhánh rồi cộng các nhánh cùng kết quả $B$.",
      "en": "Draw a probability tree splitting on $A$ and $\\bar{A}$, multiply along branches, and sum branches yielding $B$."
    },
    "why": {
      "vi": "Giúp tránh nghịch lý tỉ lệ nền trong xét nghiệm y khoa, kiểm định chất lượng và học máy.",
      "en": "Prevents base-rate fallacy in medical screening, quality testing, and machine learning."
    },
    "specs": [
      [
        {
          "vi": "Toàn phần",
          "en": "Total prob."
        },
        {
          "vi": "$P(B)=P(A)P(B\\mid A)+P(\\bar{A})P(B\\mid\\bar{A})$",
          "en": "$P(B)=P(A)P(B\\mid A)+P(\\bar{A})P(B\\mid\\bar{A})$"
        }
      ],
      [
        {
          "vi": "Bayes",
          "en": "Bayes"
        },
        {
          "vi": "$P(A\\mid B)=\\frac{P(A)P(B\\mid A)}{P(B)}$",
          "en": "$P(A\\mid B)=\\frac{P(A)P(B\\mid A)}{P(B)}$"
        }
      ]
    ],
    "fact": {
      "vi": "Một xét nghiệm chính xác 99% cho bệnh hiếm 0.1% vẫn có xác suất dương tính giả rất cao nếu bỏ qua tỉ lệ nền!",
      "en": "A 99%-accurate test for a 0.1%-rare disease still has a high false-positive rate if base rates are ignored!"
    }
  }
};

window.EXPLORE_CONFIG = {
  storagePrefix: "math-junior-explore",
  brand: { vi: "Khám phá Math Junior", en: "Math Junior Explorer (Grades 10–12)" }
};
