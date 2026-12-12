---
layout: thtt_article
title: "Giải đáp Đố vui: Tổng độ dài các đoạn thẳng nhỏ nhất"
slug: "giai-dap-do-vui-tong-do-dai-cac-doan-thang-nho-nhat"
section: "Giải trí toán học"
author: "Nguyễn Việt Hải (Hà Nội)"
issue: 568
month: 10
year: 2024
magazine_pages: "35–37"
pages: "35–37"
lang: vi
permalink: /thtt/568/giai-dap-do-vui-tong-do-dai-cac-doan-thang-nho-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/photos/sec-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

Trên một bản đồ địa lí, mỗi bến xe ô tô được biểu thị bởi một điểm, mỗi tuyến đường nối hai bến xe được biểu thị bởi một đoạn thẳng. Một hệ hữu hạn các điểm và một số đoạn thẳng nối các điểm đó trên mặt phẳng được gọi là *liên thông* nếu từ một điểm bất kì của hệ có thể đi theo các đoạn thẳng của hệ đến được điểm bất kì khác của hệ.

Cho bốn điểm $A, B, C, D$ trên một mặt phẳng thỏa mãn điều kiện $AB = BC = a$, $CD = b$, $AB \perp BC$, $AC \perp BD$ và $2BD > AC$. Trên hình 1 cho bốn bến xe $A, B, C, D$ thỏa mãn điều kiện trên mà chưa có tuyến xe nào được xây dựng. Hãy xác định bến xe $E$ và chỉ ra các tuyến xe cần xây dựng sao cho hệ năm bến xe $A, B, C, D, E$ với các tuyến xe là liên thông và tổng độ dài các tuyến xe là nhỏ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-09-hinh1.svg' | relative_url }}" alt="Hình 1 — Bốn bến xe A, B, C, D">
  <figcaption>Hình 1.</figcaption>
</figure>

**Lời giải.** Ta cần hai Bổ đề (bạn đọc tự chứng minh):

- **Bổ đề 1.** Cho tam giác cân $ACN$ với $AN = NC$ và tam giác $ACM$ với $MN \parallel AC$ thì $AN + NC < AM + MC$.
- **Bổ đề 2 (điểm Torricelli trong tam giác).** Cho tam giác $ABF$ có các góc không vượt quá $120^\circ$. Lấy điểm $M$ nằm trong hoặc trên cạnh tam giác $ABF$ thì tổng $MA + MB + MF$ nhỏ nhất khi $M$ trùng điểm $P$ sao cho $\widehat{APB} = \widehat{BPF} = \widehat{FPA} = 120^\circ$. Khi $\widehat{BAF} \ge 120^\circ$, tổng nhỏ nhất bằng $AB + AF$. Điểm $P$ gọi là *điểm Torricelli* của $\triangle ABF$, ký hiệu $T(ABF) = PA + PB + PF$. Khi $\triangle ABF$ vuông cân tại $A$ thì $\widehat{ABP} = 15^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-09-hinh2.svg' | relative_url }}" alt="Hình 2 — Dựng hình vuông ABCF và các điểm Torricelli">
  <figcaption>Hình 2.</figcaption>
</figure>

*Trở lại bài toán.* Dựng hình vuông $ABCF$ cạnh $AB = 2$ (đơn vị dài), hai đường chéo $AC, BF$ vuông góc tại $H$. Gọi tia đối của tia $FB$ là $Fx$. *(Tác giả điều chỉnh điều kiện từ $2BD > AC$ thành $BD \ge AC$ để giảm độ phức tạp; khi đó $D$ thuộc tia $Fx$.)*

Gọi $E, P$ lần lượt là điểm Torricelli của các tam giác vuông cân $ABC$ và $ABF$. Gọi $Q$ là đỉnh tam giác đều $AFQ$ sao cho $BQ$ cắt $AF$. Trong $\triangle BAQ$ cân tại $A$, $\widehat{BAQ} = 150^\circ$ nên $\widehat{ABQ} = \widehat{AQB} = 15^\circ$ và $\widehat{FQC} = 15^\circ = \widehat{BAE}$. Trên tia $HF$ lấy $K$ sao cho $CK = CA = AK = 2\sqrt{2}$. Gọi $V = AK \cap BQ$, ta có $\triangle AFP = \triangle AQV$ (g.c.g) nên $T(BAF) = BQ = CQ = T(ACF) = T(ABC)$. Lại có $\triangle BAK = \triangle QAC$ (c.g.c) nên $BK = QC = QB$.

Trong tam giác vuông $BHP$ có $\widehat{PBH} = 30^\circ$, $BH = \sqrt{2}$, nên $BP = 2PH$, $PH = \dfrac{\sqrt{6} }{3}$, $3PH = \sqrt{6}$. Từ đó:
$$T(ABC) = BQ = T(ABF) = AP + 2BP = \sqrt{2} + \sqrt{6} \quad (1).$$

Trên tia $Fx$ lấy điểm $D$ ($D \ne F$), dựng tam giác đều $ADG$ sao cho $BG$ cắt $AD$, tương tự có $T(ABD) = BG$. Từ $\triangle AFD = \triangle AQG$ (c.g.c) suy ra $\widehat{AQG} = \widehat{AFD} = 135^\circ$. Vì $\widehat{AQC} = 45^\circ$ nên $C, Q, G$ thẳng hàng; tức là khi $D$ chạy trên tia $Fx$ thì $G$ chạy trên tia $Qz$ (tia đối của tia $QC$) $(2)$.

Xét vị trí và số đoạn nối từ điểm $M$ tới $A, B, C, D$:
- Nếu $M$ nối với cả $4$ điểm $A, B, C, D$: hạ $MN \perp BD$, theo Bổ đề 1 ta có $S(H; HD) = HA + HB + HC + HD = 3\sqrt{2} + HD$ là nhỏ nhất.
- Nếu $M$ nối với $3$ điểm và điểm thứ tư nối với một đỉnh, ký hiệu $S(ABC; CD) = T(ABC) + CD$. Ta xét bốn tổng:
  - $S_1 = S(ABC; AD) = S(ABC; CD) = T(ABC) + AD$,
  - $S_2 = S(ABD; BC) = S(CBD; AB) = T(ABD) + 2$,
  - $S_3 = S(ABD; CD) = S(CBD; AD) = T(ABD) + CD$,
  - $S_4 = S(ACD; AB) = S(ACD; BC) = T(ACD) + 2$.
- Khi $D \equiv F$: $S_1 = S_2 = S_3 = S_4 = \sqrt{2} + \sqrt{6} + 2 > 4\sqrt{2} = S(H; HF)$, nên chọn $H$.
- Khi $D \in Fx \setminus \{F\}$: vì $BC = CF < CD$ nên $S_2 < S_3$; và theo $(2)$ so sánh hình chiếu trên $BC$ được $BG < CG \Rightarrow S_2 < S_4$. Tổng $S_5 = AB + BC + CD > T(ABC) + CD = S_1$. Vậy chỉ cần so sánh $S_1, S_2$ và $S(H; HD)$:
  1. **So sánh $S_1 = BQ + AD$ và $S(H; HD) = 3\sqrt{2} + HD$:**
     - Nếu $D \equiv K$: $AD = AK = 2\sqrt{2}$, $S_1 = BK + 2\sqrt{2} = 3\sqrt{2} + HD = S(H; HD)$.
     - Nếu $D$ thuộc đoạn $FK$ ($D \ne K$): $S_1 = BH + HD + DK + AD > \sqrt{2} + HD + AK = 3\sqrt{2} + HD = S(H; HD)$.
     - Nếu $D$ thuộc tia $Kx$ ($D \ne K$): $S_1 = BH + HK + AD - KD < \sqrt{2} + HD + AK = S(H; HD)$.
  2. **So sánh $S_1$ và $S_2$:** Gọi $M$ là giao điểm của $BQ$ với đường tròn $(Q; 2)$. Ta có $S_2 > S_1 \Leftrightarrow BG - AD > BQ - 2 = BM$. Xét cả hai trường hợp $\widehat{FAD} \le 30^\circ$ và $30^\circ < \widehat{FAD} < 45^\circ$ đều dẫn đến $S_1 < S_2$.

**Kết luận:**
1. Nếu $D \equiv K$: cả hai phương án $S(H; HK)$ và $S_1 = S(ABC; AK)$ đều đạt tổng nhỏ nhất.
2. Nếu $D$ nằm trên đoạn $FK$ ($D \ne K$, kể cả $D \equiv F$): $S(H; HD)$ là tổng nhỏ nhất (chọn bến $E \equiv H$ nối với $A, B, C, D$).
3. Nếu $D$ nằm trên tia $Kx$ ($D \ne K$): $S_1 = S(ABC; AD)$ là tổng nhỏ nhất.

*Nhận xét.* Khi $D$ nằm trên đoạn $HF$, đặt $HX = x \approx 0{,}9987685$: nếu $HD > HX$ thì $S_3 > S_H$, còn nếu $0 \le HD < HX$ thì $S_3 < S_H$.
