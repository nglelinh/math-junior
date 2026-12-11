---
layout: thtt_article
title: "Một vài kết quả đẹp của hình học chứng minh bằng phương pháp diện tích, thể tích"
slug: "08-mot-vai-ket-qua-dep-cua-hinh-hoc-dien-tich-the-tich"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Võ Giang Giai (TP. Hồ Chí Minh)"
issue: 241
month: "07"
year: 1997
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/241/08-mot-vai-ket-qua-dep-cua-hinh-hoc-dien-tich-the-tich/
---

Để có những kết quả sau, trước hết ta phải chứng minh 2 bổ đề quen thuộc sau:

### Bổ đề 1

Cho $0 < \widehat{xOy} < 180^\circ$; $A, A' \in Ox$; $B, B' \in Oy$. Ta có:
$$\frac{S_{OAB}}{S_{OA'B'}} = \frac{OA \cdot OB}{OA' \cdot OB'}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-18-bo-de-1-dien-tich.svg' | relative_url }}" alt="Góc xOy bằng phi với các điểm A, A' trên Ox và B, B' trên Oy">
  <figcaption>Hình 1 — Bổ đề 1 về tỉ số diện tích</figcaption>
</figure>

**Chứng minh.** Đặt $\widehat{xOy} = \varphi$. Ta có:
$$S_{OAB} = \frac{1}{2}OA \cdot OB \cdot \sin\varphi, \qquad S_{OA'B'} = \frac{1}{2}OA' \cdot OB' \cdot \sin\varphi.$$
Suy ra ta có được Bổ đề 1.

### Bổ đề 2

Cho tam diện $Oxyz$; $A, A' \in Ox$; $B, B' \in Oy$; $C, C' \in Oz$. Ta có:
$$\frac{V_{OABC}}{V_{OA'B'C'}} = \frac{OA \cdot OB \cdot OC}{OA' \cdot OB' \cdot OC'}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-19-bo-de-2-the-tich.svg' | relative_url }}" alt="Tam diện Oxyz với các điểm A, A' trên Ox, B, B' trên Oy, C, C' trên Oz và đường cao AH, A'H'">
  <figcaption>Hình 2 — Bổ đề 2 về tỉ số thể tích</figcaption>
</figure>

**Giải.** Kẻ $AH, A'H' \perp (Oyz)$. Ta có:
$$\frac{AH}{A'H'} = \frac{OA}{OA'}, \qquad \frac{S_{OBC}}{S_{OB'C'}} = \frac{OB \cdot OC}{OB' \cdot OC'} \quad (\text{do Bổ đề 1}).$$

Mà $V_{OABC} = \dfrac{1}{3}AH \cdot S_{OBC}$ và $V_{OA'B'C'} = \dfrac{1}{3}A'H' \cdot S_{OB'C'}$. Suy ra ta có được Bổ đề 2.

### Bài toán 1

Cho $\triangle ABC$, $O$ nằm trong tam giác; $AO, BO, CO$ cắt $BC, CA, AB$ tương ứng tại $A', B', C'$. Chứng minh rằng:
$$S_{A'B'C'} \le \frac{1}{4}S_{ABC},$$
dấu "$=$" xảy ra $\Leftrightarrow O$ là trọng tâm tam giác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-20-bai-toan-1-tam-giac.svg' | relative_url }}" alt="Tam giác ABC với điểm O bên trong, các giao điểm A', B', C' và đường cao OM, BN">
  <figcaption>Hình 3 — Bài toán 1 trong tam giác $ABC$</figcaption>
</figure>

**Giải.** Đặt $S = S_{ABC}$, $S' = S_{A'B'C'}$, $S_A = S_{OBC}$, $S_B = S_{OCA}$, $S_C = S_{OAB}$.

Kẻ $OM, BN \perp AC$, ta có:
$$\frac{OB'}{BB'} = \frac{OM}{BM} \quad \text{(tức } \frac{OM}{BN}\text{)} = \frac{\frac{1}{2}AC \cdot OM}{\frac{1}{2}AC \cdot BN} = \frac{S_B}{S}.$$

Chứng minh tương tự: $\dfrac{OC'}{CC'} = \dfrac{S_C}{S}$. Theo Bổ đề 1:
$$\frac{S_{OB'C'}}{S_A} = \frac{OB' \cdot OC'}{OB \cdot OC} = \frac{OB' \cdot OC'}{(BB' - OB')(CC' - OC')} = \frac{1}{\left(\frac{BB'}{OB'} - 1\right)\left(\frac{CC'}{OC'} - 1\right)}$$
$$= \frac{1}{\left(\frac{S}{S_B} - 1\right)\left(\frac{S}{S_C} - 1\right)} = \frac{S_B \cdot S_C}{(S - S_B)(S - S_C)}.$$

Suy ra $S_{OB'C'} = (S - S_A)\cdot \alpha$, với $\alpha = \dfrac{S_A \cdot S_B \cdot S_C}{(S - S_A)(S - S_B)(S - S_C)}$.

Chứng minh tương tự:
$$S_{OC'A'} = (S - S_B)\cdot \alpha, \qquad S_{OA'B'} = (S - S_C)\cdot \alpha.$$

Cộng lại:
$$S' = S_{OB'C'} + S_{OC'A'} + S_{OA'B'} = [(S - S_A) + (S - S_B) + (S - S_C)]\alpha = 2S\alpha.$$

Hơn nữa, theo bất đẳng thức Cauchy thì:
$$S - S_A = S_B + S_C \ge 2\sqrt{S_B \cdot S_C}, \quad S - S_B = S_C + S_A \ge 2\sqrt{S_C \cdot S_A}, \quad S - S_C = S_A + S_B \ge 2\sqrt{S_A \cdot S_B}$$
$$\Rightarrow (S - S_A)(S - S_B)(S - S_C) \ge 8 S_A \cdot S_B \cdot S_C \Rightarrow \alpha \le \frac{1}{8}.$$

Dấu "$=$" xảy ra $\Leftrightarrow S_A = S_B = S_C \Leftrightarrow O$ là trọng tâm $\triangle ABC$.

Như vậy $S' \le \dfrac{S}{4}$, dấu "$=$" xảy ra $\Leftrightarrow O$ là trọng tâm $\triangle ABC$.

*Đặc biệt:* Nếu $O$ là tâm đường tròn nội tiếp $\triangle ABC$ thì ta có ngay kết quả bài toán trong đề thi học sinh giỏi lớp 9 toàn quốc năm 1996.

### Bài toán 2

Cho tứ diện $ABCD$, $O$ nằm trong tứ diện; $AO, BO, CO, DO$ cắt $(BCD), (ACD), (ABD), (ABC)$ tương ứng là $A', B', C', D'$. Chứng minh rằng:
$$V_{A'B'C'D'} \le \frac{1}{27}V_{ABCD}.$$
Dấu "$=$" xảy ra $\Leftrightarrow O$ là trọng tâm tứ diện.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-21-bai-toan-2-tu-dien.svg' | relative_url }}" alt="Tứ diện ABCD với điểm O bên trong và các giao điểm A', B', C', D' trên bốn mặt">
  <figcaption>Hình 4 — Bài toán 2 trong tứ diện $ABCD$</figcaption>
</figure>

**Giải.** Đặt $V = V_{ABCD}$, $V' = V_{A'B'C'D'}$, $V_A = V_{OBCD}$, $V_B = V_{OACD}$, $V_C = V_{OABD}$, $V_D = V_{OABC}$.

Kẻ $OM, BN \perp (ACD)$, ta có:
$$\frac{OB'}{BB'} = \frac{OM}{BN} = \frac{\frac{1}{3}OM \cdot S_{ACD}}{\frac{1}{3}BN \cdot S_{ACD}} = \frac{V_B}{V}.$$

Chứng minh tương tự: $\dfrac{OC'}{CC'} = \dfrac{V_C}{V}$, $\dfrac{OD'}{DD'} = \dfrac{V_D}{V}$. Theo Bổ đề 2:
$$\frac{V_{OB'C'D'}}{V_A} = \frac{OB' \cdot OC' \cdot OD'}{OB \cdot OC \cdot OD} = \frac{OB' \cdot OC' \cdot OD'}{(BB' - OB')(CC' - OC')(DD' - OD')}$$
$$= \frac{1}{\left(\frac{BB'}{OB'} - 1\right)\left(\frac{CC'}{OC'} - 1\right)\left(\frac{DD'}{OD'} - 1\right)} = \frac{1}{\left(\frac{V}{V_B} - 1\right)\left(\frac{V}{V_C} - 1\right)\left(\frac{V}{V_D} - 1\right)} = \frac{V_B V_C V_D}{(V - V_B)(V - V_C)(V - V_D)}.$$

Suy ra $V_{OB'C'D'} = (V - V_A)\cdot \alpha$, với $\alpha = \dfrac{V_A V_B V_C V_D}{(V - V_A)(V - V_B)(V - V_C)(V - V_D)}$.

Chứng minh tương tự:
$$V_{OA'C'D'} = (V - V_B)\cdot \alpha, \qquad V_{OA'B'D'} = (V - V_C)\cdot \alpha, \qquad V_{OA'B'C'} = (V - V_D)\cdot \alpha.$$

Suy ra:
$$V' = (V - V_A)\alpha + (V - V_B)\alpha + (V - V_C)\alpha + (V - V_D)\alpha = 3V\alpha.$$

Hơn nữa theo bất đẳng thức Cauchy thì:
$$V - V_A = V_B + V_C + V_D \ge 3\sqrt[3]{V_B \cdot V_C \cdot V_D}.$$
Chứng minh tương tự:
$$V - V_B \ge 3\sqrt[3]{V_A \cdot V_C \cdot V_D}, \qquad V - V_C \ge 3\sqrt[3]{V_A \cdot V_B \cdot V_D}, \qquad V - V_D \ge 3\sqrt[3]{V_A \cdot V_B \cdot V_C}.$$
Nhân bốn bất đẳng thức vế với vế:
$$(V - V_A)(V - V_B)(V - V_C)(V - V_D) \ge 81\, V_A V_B V_C V_D \Rightarrow \alpha \le \frac{1}{81}.$$

Dấu "$=$" xảy ra $\Leftrightarrow V_A = V_B = V_C = V_D \Leftrightarrow O$ là trọng tâm tứ diện.

Như vậy $V' \le \dfrac{1}{27}V$. Dấu "$=$" xảy ra $\Leftrightarrow O$ là trọng tâm tứ diện.

### Bài tập đề nghị

Sau đây là những bài toán có thể làm theo phương pháp trên:

1. **Bài 1.** Cho $\triangle ABC$, $BC = a, CA = b, AB = c$; $O$ là tâm đường tròn nội tiếp; $AO, BO, CO$ cắt $BC, CA, AB$ lần lượt là $A', B', C'$. Tính tỷ số $\dfrac{S_{A'B'C'}}{S_{ABC}}$.
2. **Bài 2.** Cho hình chóp $SABCD$, $ABCD$ là hình bình hành. Một mặt phẳng $(\alpha)$ cắt $SA, SB, SC, SD$ lần lượt là $A', B', C', D'$. Chứng minh rằng:
$$\frac{SA}{SA'} + \frac{SC}{SC'} = \frac{SB}{SB'} + \frac{SD}{SD'}$$
*(Đề số 57, $V_b$, bộ đề toán "Đề thi tuyển sinh", 1994).*
