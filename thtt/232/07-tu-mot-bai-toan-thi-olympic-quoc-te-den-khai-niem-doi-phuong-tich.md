---
layout: thtt_article
title: "Từ một bài toán thi Olympic quốc tế đến khái niệm \"đối phương tích\""
slug: "07-tu-mot-bai-toan-thi-olympic-quoc-te-den-khai-niem-doi-phuong-tich"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Ngô Thế Phiệt (Quảng Nam – Đà Nẵng)"
issue: 232
month: "10"
year: 1996
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/232/07-tu-mot-bai-toan-thi-olympic-quoc-te-den-khai-niem-doi-phuong-tich/
---

Trong hình học phẳng, phương tích của một điểm $P$ đối với đường tròn $C(O; R)$ được định nghĩa là số thực $\mathcal{P}(P, C) = OP^2 - R^2$, từ đó dẫn đến trục đẳng phương của hai đường tròn và tâm đẳng phương của ba đường tròn. Bài viết này xét đại lượng tương ứng $f(P, C) = OP^2 + R^2$ — gọi là *đối phương tích* — xuất phát từ một bài toán dự tuyển kì thi Olympic Toán quốc tế lần thứ XXXIV (Thổ Nhĩ Kì, 1993).

### Bài toán xuất phát (IMO 1993 — Dự tuyển)

Một đường tròn $(C)$ được gọi là cắt đường tròn $(S)$ theo đường kính nếu dây cung chung của hai đường tròn là một đường kính của $(S)$.

Cho ba đường tròn $S_A, S_B, S_C$ có các tâm $A, B, C$ đôi một phân biệt. Chứng minh rằng $A, B, C$ thẳng hàng khi và chỉ khi không tồn tại duy nhất một đường tròn cắt cả $S_A, S_B, S_C$ theo đường kính. Trong trường hợp có nhiều hơn một đường tròn như vậy, mọi đường tròn cắt $S_A, S_B, S_C$ theo đường kính đều đi qua hai điểm cố định; hãy xác định vị trí hai điểm đó đối với $S_A, S_B, S_C$.

---

### 1. Định nghĩa đối phương tích

Cho đường tròn $(S_O)$ tâm $O$, bán kính $R$. **Đối phương tích** của điểm $P$ đối với $(S_O)$ là:
$$f(P; S_O) = OP^2 + R^2.$$

**Nhận xét:**
- Với mọi điểm $P$, $f(P; S_O) > 0$.
- Đường tròn tâm $P$ bán kính $\sqrt{f(P; S_O)}$ cắt $(S_O)$ theo một đường kính (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/232/figures/fig-12-doi-phuong-tich-h1.svg' | relative_url }}" alt="Hình 1 — Đường tròn tâm P bán kính √f(P, S_O) cắt đường tròn (S_O) theo đường kính">
  <figcaption>Hình 1</figcaption>
</figure>

### 2. Trục đối phương tích

**Định lí 1.** *Cho hai đường tròn $S_A(A; a)$ và $S_B(B; b)$ với $A \ne B$. Quỹ tích các điểm $P$ có cùng đối phương tích đối với $S_A$ và $S_B$ là một đường thẳng $(\Delta)$ vuông góc với $AB$ tại điểm $N$ thỏa mãn:*
$$\frac{\overline{NA}}{\overline{NB}} = -\frac{AB^2 + b^2 - a^2}{AB^2 + a^2 - b^2}.$$

**Chứng minh.** Hạ $PN \perp AB$ (Hình 2). Ta có:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/232/figures/fig-13-doi-phuong-tich-h2.svg' | relative_url }}" alt="Hình 2 — Trục đối phương tích Δ của hai đường tròn S_A và S_B">
  <figcaption>Hình 2 — Trục đối phương tích Δ</figcaption>
</figure>

$$\begin{aligned}
f(P, S_A) = f(P, S_B) &\iff AP^2 + a^2 = BP^2 + b^2 \\
&\iff PA^2 - PB^2 = b^2 - a^2 \\
&\iff (PN^2 + NA^2) - (PN^2 + NB^2) = b^2 - a^2 \\
&\iff AN^2 - BN^2 = b^2 - a^2 \\
&\iff (\overline{NA} + \overline{NB})(\overline{NA} - \overline{NB}) = b^2 - a^2 \\
&\iff \begin{cases}
\overline{NA} = \dfrac{1}{2}\left(\dfrac{b^2 - a^2}{\overline{BA}} + \overline{BA}\right) = \dfrac{AB^2 + b^2 - a^2}{2\overline{BA}} \\[8pt]
\overline{NB} = \dfrac{1}{2}\left(\dfrac{b^2 - a^2}{\overline{BA}} - \overline{BA}\right) = -\dfrac{AB^2 + a^2 - b^2}{2\overline{BA}}
\end{cases} \\
&\iff \frac{\overline{NA}}{\overline{NB}} = -\frac{AB^2 + b^2 - a^2}{AB^2 + a^2 - b^2}.
\end{aligned}$$

**Định nghĩa.** Đường thẳng $(\Delta) \perp AB$ tại $N$ xác định bởi tỉ số trên được gọi là **trục đối phương tích** của hai đường tròn $S_A(A; a)$ và $S_B(B; b)$.

### 3. Tâm đối phương tích của ba đường tròn có ba tâm không thẳng hàng

**Định lí 2.** *Cho ba đường tròn $S_A(A; a)$, $S_B(B; b)$, $S_C(C; c)$. Điều kiện cần và đủ để $A, B, C$ không thẳng hàng là tồn tại duy nhất một điểm $P$ có cùng đối phương tích đối với cả ba đường tròn.*

**Chứng minh.** Gọi $\Delta_1, \Delta_2, \Delta_3$ lần lượt là trục đối phương tích của các cặp $(S_A, S_B)$, $(S_B, S_C)$, $(S_C, S_A)$ (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/232/figures/fig-14-doi-phuong-tich-h3.svg' | relative_url }}" alt="Hình 3 — Tâm đối phương tích P của ba đường tròn có 3 tâm không thẳng hàng">
  <figcaption>Hình 3 — Tâm đối phương tích P</figcaption>
</figure>

Khi đó:
$$f(P, S_A) = f(P, S_B) = f(P, S_C) \iff \begin{cases} P \in \Delta_1 \\ P \in \Delta_2 \\ P \in \Delta_3 \end{cases} \iff \Delta_1, \Delta_2, \Delta_3 \text{ đồng quy tại } P \iff A, B, C \text{ không thẳng hàng}.$$

### 4. Trường hợp ba tâm $A, B, C$ thẳng hàng

**Định lí 3.** *Khi ba tâm $A, B, C$ thẳng hàng, nếu tồn tại điểm có cùng đối phương tích đối với $S_A, S_B, S_C$ thì tồn tại vô số điểm như vậy.*

**Chứng minh.** Do $\Delta_1, \Delta_2, \Delta_3$ cùng vuông góc với đường thẳng chứa $A, B, C$ nên chúng hoặc đôi một song song, hoặc trùng nhau:

- Nếu $\Delta_1 \parallel \Delta_2 \parallel \Delta_3$ thì không có điểm nào có cùng đối phương tích với cả ba đường tròn.
- Nếu $\Delta_1 \equiv \Delta_2 \equiv \Delta_3 \equiv \Delta$: mọi điểm $P \in \Delta$ đều có cùng đối phương tích với ba đường tròn, nên có vô số đường tròn cắt $S_A, S_B, S_C$ theo đường kính.

Gọi $N$ là giao điểm của $\Delta$ với đường thẳng $AB$, đặt:
$$r^2 = NA^2 + a^2 = NB^2 + b^2 = NC^2 + c^2.$$

Với mọi $P \in \Delta$, đặt:
$$R^2 = f(P, S_A) = f(P, S_B) = f(P, S_C) = PA^2 + a^2 = PB^2 + b^2 = PC^2 + c^2 = PN^2 + NA^2 + a^2.$$

Đường tròn $(P; R)$ cắt $S_A, S_B, S_C$ theo đường kính và cắt đường thẳng $AB$ tại hai điểm $E, F$ đối xứng qua $N$ với:
$$NE = NF = \sqrt{R^2 - NP^2} = \sqrt{NA^2 + a^2} = r.$$

Hai điểm $E, F$ không phụ thuộc vào $P$, nên cố định trên $AB$.

**Hệ quả.** *Nếu ba đường tròn $S_A(A; a)$, $S_B(B; b)$, $S_C(C; c)$ có ba tâm nằm trên một đường thẳng $d$ và tồn tại đường tròn cắt cả ba theo đường kính, thì tồn tại vô số đường tròn như thế. Chúng tạo thành một chùm đường tròn có tâm nằm trên đường thẳng $\Delta \perp d$ tại $N$ (với $NA^2 + a^2 = NB^2 + b^2 = NC^2 + c^2$) và cùng đi qua hai điểm đế $E, F \in d$ đối xứng qua $N$ thỏa mãn $NE = NF = \sqrt{NA^2 + a^2}$.*

Tương tự như phương tích, trục đẳng phương và tâm đẳng phương trong hình học phẳng, khái niệm *đối phương tích* cũng mở ra nhiều bài toán tương ứng thú vị cho bạn đọc tự khai thác.
