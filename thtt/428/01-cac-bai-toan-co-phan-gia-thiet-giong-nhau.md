---
layout: thtt_article
title: "Các bài toán có phần giả thiết giống nhau"
slug: "01-cac-bai-toan-co-phan-gia-thiet-giong-nhau"
section: "Dành cho Trung học cơ sở"
author: "Đỗ Quang Minh (GV THCS Nguyễn Bá Ngọc, Tuy An, Phú Yên)"
issue: 428
month: "02"
year: 2013
magazine_pages: "1–2, tiếp tr. 10"
pages: "1–2, 10"
lang: vi
permalink: /thtt/428/01-cac-bai-toan-co-phan-gia-thiet-giong-nhau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Khi học toán cùng với việc tìm hiểu lời giải cho mỗi bài toán trên cơ sở khai thác các kiến thức toán học với nhiều hình thức khác nhau thì việc tổng hợp các bài toán có phần giả thiết giống nhau để hình thành một bài toán có nhiều câu hỏi cũng là một cách không kém phần thú vị.

**Bài toán.** *Cho tam giác $ABC$ và một điểm $O$ nằm trong tam giác đó. Các tia $AO, BO, CO$ cắt các cạnh $BC, CA, AB$ theo thứ tự tại $M, N, P$. Chứng minh rằng:*

1) $\dfrac{OM}{AM} + \dfrac{ON}{BN} + \dfrac{OP}{CP} = 1$; &emsp;
2) $\dfrac{OA}{AM} + \dfrac{OB}{BN} + \dfrac{OC}{CP} = 2$;

3) $\dfrac{AM}{OM} + \dfrac{BN}{ON} + \dfrac{CP}{OP} \ge 9$; &emsp;
4) $\dfrac{OA}{OM} + \dfrac{OB}{ON} + \dfrac{OC}{OP} \ge 6$;

5) $\dfrac{AM}{OA} + \dfrac{BN}{OB} + \dfrac{CP}{OC} \ge \dfrac{9}{2}$; &emsp;
6) $\dfrac{OM}{OA} + \dfrac{ON}{OB} + \dfrac{OP}{OC} \ge \dfrac{3}{2}$;

7) Trong ba tỉ số $\dfrac{OA}{OM}; \dfrac{OB}{ON}; \dfrac{OC}{OP}$ có ít nhất một tỉ số không nhỏ hơn $2$ và ít nhất một tỉ số không lớn hơn $2$.

8) $\dfrac{OA}{OM} \cdot \dfrac{OB}{ON} \cdot \dfrac{OC}{OP} \ge 8$; &emsp;
9) $\dfrac{AM}{OM} \cdot \dfrac{BN}{ON} \cdot \dfrac{CP}{OP} \ge 27$; &emsp;
10) $\dfrac{AM}{OA} \cdot \dfrac{BN}{OB} \cdot \dfrac{CP}{OC} \ge \dfrac{27}{8}$;

11) $\sqrt{\dfrac{OA}{OM}} + \sqrt{\dfrac{OB}{ON}} + \sqrt{\dfrac{OC}{OP}} \ge 3\sqrt{2}$; &emsp;
12) $\sqrt{\dfrac{AM}{OA}} + \sqrt{\dfrac{BN}{OB}} + \sqrt{\dfrac{CP}{OC}} \ge \dfrac{3}{2}\sqrt{6}$; &emsp;
13) $\sqrt{\dfrac{OM}{AM}} + \sqrt{\dfrac{ON}{BN}} + \sqrt{\dfrac{OP}{CP}} \le \sqrt{3}$;

14) Xác định vị trí của điểm $O$ để $OA \cdot BC + OB \cdot CA + OC \cdot AB$ đạt giá trị nhỏ nhất.

15) Đặt $BC = a, AC = b, AB = c$ và gọi $d_a, d_b, d_c$ tương ứng là các khoảng cách từ $O$ đến các cạnh $BC, CA, AB$. Xác định vị trí của điểm $O$ để:
a) Tích $d_a \cdot d_b \cdot d_c$ đạt giá trị lớn nhất.
b) Tổng $\dfrac{a}{d_a} + \dfrac{b}{d_b} + \dfrac{c}{d_c}$ đạt giá trị nhỏ nhất.

**Lời giải.** Gọi $S_1, S_2, S_3, S$ lần lượt là diện tích các tam giác $OBC, OCA, OAB$ và $ABC$. Dựng $AH \perp BC$ ($H \in BC$), $OK \perp BC$ ($K \in BC$) thì $AH \parallel OK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/figures/fig-01-tam-giac-abc-diem-o.svg' | relative_url }}" alt="Hình vẽ tam giác ABC với điểm O bên trong">
  <figcaption>Hình vẽ Bài toán</figcaption>
</figure>

**1)** Áp dụng định lí Thales, ta có $\dfrac{OM}{AM} = \dfrac{OK}{AH} = \dfrac{OK \cdot BC}{AH \cdot BC} = \dfrac{S_1}{S}$. Tương tự $\dfrac{ON}{BN} = \dfrac{S_2}{S}$; $\dfrac{OP}{CP} = \dfrac{S_3}{S}$. Từ đó

$$\frac{OM}{AM} + \frac{ON}{BN} + \frac{OP}{CP} = \frac{S_1 + S_2 + S_3}{S} = 1 \text{ (đpcm).}$$

**2)** Từ câu 1, suy ra $\dfrac{AM - OA}{AM} + \dfrac{BN - OB}{BN} + \dfrac{CP - OC}{CP} = 1 \Leftrightarrow 3 - \left(\dfrac{OA}{AM} + \dfrac{OB}{BN} + \dfrac{OC}{CP}\right) = 1 \Leftrightarrow \dfrac{OA}{AM} + \dfrac{OB}{BN} + \dfrac{OC}{CP} = 2$.

**3)** Áp dụng BĐT Bunyakovsky và câu 1:

$$3^2 = \left(\sqrt{\frac{OM}{AM}}\cdot\sqrt{\frac{AM}{OM}} + \sqrt{\frac{ON}{BN}}\cdot\sqrt{\frac{BN}{ON}} + \sqrt{\frac{OP}{CP}}\cdot\sqrt{\frac{CP}{OP}}\right)^2 \le \left(\frac{OM}{AM} + \frac{ON}{BN} + \frac{OP}{CP}\right)\left(\frac{AM}{OM} + \frac{BN}{ON} + \frac{CP}{OP}\right)$$

suy ra $\dfrac{AM}{OM} + \dfrac{BN}{ON} + \dfrac{CP}{OP} \ge 9$.

**4)** Từ câu 3: $\dfrac{OM + OA}{OM} + \dfrac{ON + OB}{ON} + \dfrac{OP + OC}{OP} \ge 9 \Leftrightarrow \dfrac{OA}{OM} + \dfrac{OB}{ON} + \dfrac{OC}{OP} \ge 6$.

**5)** Áp dụng BĐT Bunyakovsky và câu 2: $9 \le 2\left(\dfrac{AM}{OA} + \dfrac{BN}{OB} + \dfrac{CP}{OC}\right)$, suy ra đpcm.

**6)** Theo câu 5: $\dfrac{OM + OA}{OA} + \dfrac{ON + OB}{OB} + \dfrac{OP + OC}{OC} \ge \dfrac{9}{2} \Leftrightarrow \dfrac{OM}{OA} + \dfrac{ON}{OB} + \dfrac{OP}{OC} \ge \dfrac{3}{2}$.

**7)** Chứng minh phản chứng:
- Nếu cả ba tỉ số $> 2$ thì tổng nghịch đảo $< \dfrac{3}{2}$ (trái với câu 6).
- Nếu cả ba tỉ số $< 2$ thì tổng ba tỉ số $< 6$ (trái với câu 4).

**8)** Ta có $\dfrac{OA}{OM} = \dfrac{S_2 + S_3}{S_1} \ge 2\sqrt{\dfrac{S_2S_3}{S_1^2}}$. Nhân ba BĐT tương tự được $\dfrac{OA}{OM}\cdot\dfrac{OB}{ON}\cdot\dfrac{OC}{OP} \ge 8$.

**9)** Ta có $\dfrac{AM}{OM} = \dfrac{S_1 + S_2 + S_3}{S_1} \ge 3\sqrt[3]{\dfrac{S_1S_2S_3}{S_1^3}}$. Nhân ba BĐT tương tự thu được $\dfrac{AM}{OM}\cdot\dfrac{BN}{ON}\cdot\dfrac{CP}{OP} \ge 27$.

**10)** Theo BĐT Cauchy và câu 2: $3\sqrt[3]{\dfrac{OA}{AM}\cdot\dfrac{OB}{BN}\cdot\dfrac{OC}{CP}} \le 2 \Leftrightarrow \dfrac{OA}{AM}\cdot\dfrac{OB}{BN}\cdot\dfrac{OC}{CP} \le \dfrac{8}{27}$, nghịch đảo suy ra đpcm.

**11)** Theo BĐT Cauchy và câu 8: $\sqrt{\dfrac{OA}{OM}} + \sqrt{\dfrac{OB}{ON}} + \sqrt{\dfrac{OC}{OP}} \ge 3\sqrt[3]{\sqrt{8}} = 3\sqrt{2}$.

**12)** Theo BĐT Cauchy và câu 10: $\sqrt{\dfrac{AM}{OA}} + \sqrt{\dfrac{BN}{OB}} + \sqrt{\dfrac{CP}{OC}} \ge 3\sqrt[3]{\sqrt{\dfrac{27}{8}}} = \dfrac{3}{2}\sqrt{6}$.

**13)** Theo BĐT Bunyakovsky và câu 1: $\left(\sqrt{\dfrac{OM}{AM}} + \sqrt{\dfrac{ON}{BN}} + \sqrt{\dfrac{OP}{CP}}\right)^2 \le 3\left(\dfrac{OM}{AM} + \dfrac{ON}{BN} + \dfrac{OP}{CP}\right) = 3$, suy ra $\le \sqrt{3}$.

**14)** Ta có $OA + OK \ge AH \Rightarrow OA \cdot BC \ge 2S - 2S_1$ (đẳng thức khi $O \in AH$). Tương tự $OB \cdot CA \ge 2S - 2S_2$, $OC \cdot AB \ge 2S - 2S_3$. Cộng vế theo vế được $OA \cdot BC + OB \cdot CA + OC \cdot AB \ge 4S$. Giá trị nhỏ nhất bằng $4S$, đạt được khi $O$ là trực tâm tam giác $ABC$.

**15)**
a) $(d_ad_bd_c)(abc) = (ad_a)(bd_b)(cd_c) \le \left(\dfrac{ad_a + bd_b + cd_c}{3}\right)^3 = \left(\dfrac{2S}{3}\right)^3 \Rightarrow d_ad_bd_c \le \dfrac{8S^3}{27abc}$. Đẳng thức khi $ad_a = bd_b = cd_c$, tức $O$ là trọng tâm tam giác $ABC$.

b) Nhân $2S = ad_a + bd_b + cd_c$ với $\dfrac{a}{d_a} + \dfrac{b}{d_b} + \dfrac{c}{d_c}$ và áp dụng BĐT Cauchy cho từng cặp $\dfrac{d_a}{d_b} + \dfrac{d_b}{d_a} \ge 2$, ta được

$$\frac{a}{d_a} + \frac{b}{d_b} + \frac{c}{d_c} \ge \frac{(a + b + c)^2}{2S}.$$

Đẳng thức khi $d_a = d_b = d_c$, hay $O$ là tâm đường tròn nội tiếp tam giác $ABC$. $\blacksquare$

*Đề xuất tự luyện:* Cho tam giác nhọn $ABC$ và điểm $M$ bất kì nằm trong tam giác đó. Gọi $H, K, L$ lần lượt là hình chiếu của $M$ trên các cạnh $BC, CA, AB$. Hãy tự tìm phần kết luận cho các bài toán từ giả thiết này!
