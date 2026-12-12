---
layout: thtt_article
title: "Hướng dẫn giải Đề thi tuyển sinh vào lớp 10 THPT chuyên TP. Hà Nội năm học 2016 – 2017"
slug: 04-huong-dan-giai-de-thi-vao-10-thpt-chuyen-ha-noi-2016-2017
section: "Hướng dẫn giải đề thi"
author: "Dương Tú (Hà Nội) giới thiệu"
issue: 472
month: "10"
year: 2016
magazine_pages: "6–7, tiếp tr. 9"
pages: [8, 9, 11]
lang: vi
permalink: /thtt/472/04-huong-dan-giai-de-thi-vao-10-thpt-chuyen-ha-noi-2016-2017/
---

*(Đề thi đã giới thiệu trên TH&amp;TT số 471, tháng 9/2016)*

### Bài 1
**1)** Điều kiện xác định: $x \ge 1$ hoặc $x \le 0$. Biến đổi phương trình:

$$x^4 - 2x^3 + x - \sqrt{2(x^2 - x)} = 0 \Leftrightarrow (x^2 - x)^2 - (x^2 - x) - \sqrt{2(x^2 - x)} = 0 \quad (1).$$

Đặt ẩn phụ $t = \sqrt{2(x^2 - x)} \ge 0$, khi đó $x^2 - x = \dfrac{t^2}{2}$. Phương trình $(1)$ trở thành:

$$\frac{t^4}{4} - \frac{t^2}{2} - t = 0 \Leftrightarrow t(t - 2)(t^2 + 2t + 2) = 0 \Leftrightarrow t = 0 \text{ hoặc } t = 2.$$

- Trường hợp $t = 0$: $x^2 - x = 0 \Leftrightarrow x \in \{0; 1\}$ (thỏa mãn).
- Trường hợp $t = 2$: $\sqrt{2(x^2 - x)} = 2 \Leftrightarrow x^2 - x - 2 = 0 \Leftrightarrow (x + 1)(x - 2) = 0 \Leftrightarrow x \in \{-1; 2\}$ (thỏa mãn).

Tập nghiệm của phương trình là $S = \{-1; 0; 1; 2\}$.

**2)** Cộng vế theo vế hai phương trình của hệ, thu được:

$$4x^2 - 4xy^2 + y^4 + x^2 - 4x + 4 = 0 \Leftrightarrow (2x - y^2)^2 + (x - 2)^2 = 0$$

$$\Leftrightarrow \begin{cases} x = 2 \\ 2x - y^2 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 2 \\ y = \pm 2 \end{cases}.$$

Thử lại vào hệ ban đầu, chỉ có cặp $(x; y) = (2; 2)$ thỏa mãn.

---

### Bài 2
**1)** Từ giả thiết $a^3 + b^3 + c^3 = 3abc$, biến đổi thành:

$$(a + b + c)\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right] = 0 \Leftrightarrow \left[\begin{aligned} a + b + c &= 0 \\ a = b &= c \end{aligned}\right.$$

Do $a, b, c$ đôi một phân biệt nên $a + b + c = 0$, suy ra $a^2 + b^2 - c^2 = -2ab$ (và tương tự cho hai mẫu còn lại). Khi đó:

$$P = \frac{ab^2}{a^2 + b^2 - c^2} + \frac{bc^2}{b^2 + c^2 - a^2} + \frac{ca^2}{c^2 + a^2 - b^2} = \frac{ab^2}{-2ab} + \frac{bc^2}{-2bc} + \frac{ca^2}{-2ca} = -\frac{1}{2}(a + b + c) = 0.$$

**2)** Phương trình $2^x \cdot x^2 = 9y^2 + 6y + 16$ tương đương với $2^x \cdot x^2 = (3y + 1)^2 + 15$.

- *Trường hợp 1:* $x$ lẻ, viết $x = 2k + 1$ thì $2^x x^2 = 2 \cdot 4^k \cdot x^2$. Vì $4^k \equiv 1 \pmod 3$ và $x^2 \equiv 0 \text{ hoặc } 1 \pmod 3$, vế trái chia $3$ dư $0$ hoặc $2$, trong khi vế phải $(3y+1)^2 + 15 \equiv 1 \pmod 3$. Trường hợp này vô nghiệm.
- *Trường hợp 2:* $x$ chẵn, đặt $x = 2k$ ($k \in \mathbb{N}$):

$$2^{2k} x^2 - (3y + 1)^2 = 15 \Leftrightarrow (2^k x - 3y - 1)(2^k x + 3y + 1) = 15.$$

Vì $x, y \in \mathbb{N}$ nên $2^k x + 3y + 1 > 2^k x - 3y - 1$. Xét các ước dương của $15$:

- $\begin{cases} 2^k x - 3y - 1 = 1 \\ 2^k x + 3y + 1 = 15 \end{cases} \Rightarrow \begin{cases} y = 2 \\ 2^k \cdot 2k = 8 \end{cases}$ (không có nghiệm tự nhiên $k$).
- $\begin{cases} 2^k x - 3y - 1 = 3 \\ 2^k x + 3y + 1 = 5 \end{cases} \Rightarrow \begin{cases} y = 0 \\ 2^k \cdot 2k = 4 \end{cases} \Rightarrow y = 0,\; k = 1 \Rightarrow x = 2$.

Kết luận: $(x; y) = (2; 0)$.

---

### Bài 3
**1)** Áp dụng kỹ thuật Cauchy ngược dấu:

$$\frac{2a^2}{a + b^2} + \frac{2b^2}{b + c^2} + \frac{2c^2}{c + a^2} = 2(a + b + c) - \left(\frac{2ab^2}{a + b^2} + \frac{2bc^2}{b + c^2} + \frac{2ca^2}{c + a^2}\right).$$

Theo bất đẳng thức AM–GM: $a + b^2 \ge 2b\sqrt{a}$, $b + c^2 \ge 2c\sqrt{b}$, $c + a^2 \ge 2a\sqrt{c}$, nên:

$$\frac{2ab^2}{a + b^2} + \frac{2bc^2}{b + c^2} + \frac{2ca^2}{c + a^2} \le b\sqrt{a} + c\sqrt{b} + a\sqrt{c} \le \frac{b + ab}{2} + \frac{c + bc}{2} + \frac{a + ca}{2}.$$

Ta cần chứng minh:

$$2(a + b + c) - \frac{a + b + c + ab + bc + ca}{2} \ge a + b + c \Leftrightarrow a + b + c \ge ab + bc + ca.$$

Từ giả thiết $a^2 + b^2 + c^2 = 3$, ta có $(a + b + c)^2 \le 3(a^2 + b^2 + c^2) = 9 \Rightarrow a + b + c \le 3$. Do đó:

$$(a + b + c)^2 \ge 3(ab + bc + ca) \ge (a + b + c)(ab + bc + ca) \Rightarrow a + b + c \ge ab + bc + ca.$$

Vậy $\dfrac{2a^2}{a + b^2} + \dfrac{2b^2}{b + c^2} + \dfrac{2c^2}{c + a^2} \ge a + b + c$.

**2)** Đặt $A = 2 + 2\sqrt{12n^2 + 1}$. Chuyển vế bình phương ta được:

$$A - 2 = 2\sqrt{12n^2 + 1} \Rightarrow A^2 - 4A = 48n^2 \quad (1).$$

Từ $(1)$ suy ra $A^2 \vdots 4 \Rightarrow A$ chẵn, đặt $A = 2k$ ($k \in \mathbb{Z}^+$). Thay vào $(1)$ được $k^2 - 2k = 12n^2$ $(2)$, kéo theo $k$ chẵn, đặt $k = 2m$. Thay vào $(2)$ thu được $m(m - 1) = 3n^2$.

Vì $\gcd(m, m - 1) = 1$ nên xảy ra hai khả năng:

- Nếu $m \vdots 3$: đặt $m = 3a^2$, $m - 1 = b^2$ ($a, b \in \mathbb{Z}^+$), suy ra $3a^2 - b^2 = 1 \Rightarrow b^2 + 1 \vdots 3$ (vô lý vì số chính phương chia $3$ dư $0$ hoặc $1$).
- Nếu $(m - 1) \vdots 3$: đặt $m = a^2$, $m - 1 = 3b^2$ ($a, b \in \mathbb{Z}^+$), khi đó $A = 4m = (2a)^2$ là số chính phương.

---

### Bài 4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/de-ha-noi-bai4-hinh-1.svg' | relative_url }}" alt="Hình vẽ Bài 4.1 Đề thi vào lớp 10 chuyên Hà Nội 2016–2017">
  <figcaption>Bài 4 — Hình 1</figcaption>
</figure>

**1)** Gọi $L$ là điểm đối xứng của $A$ qua tâm $O$, suy ra $BHCL$ là hình bình hành nên $HL$ đi qua trung điểm $M$ của $BC$. Do đó $P, H, M, L$ thẳng hàng, kéo theo $\widehat{APH} = 90^\circ$. Năm điểm $A, P, C', H, B'$ cùng nằm trên đường tròn đường kính $AH$, dẫn đến $\widehat{AB'P} = \widehat{AC'P}$, hay $\widehat{PC'B} = \widehat{PB'C}$. Kết hợp với $\widehat{PBC'} = \widehat{PBA} = \widehat{PCA} = \widehat{PCB'}$, ta có $\triangle PBC' \sim \triangle PCB'$.

**2)** Do $PE$ là tia phân giác góc $\widehat{BPC'}$ và $PF$ là tia phân giác góc $\widehat{CPB'}$:

$$\frac{EB}{EC'} = \frac{PB}{PC'} \quad (1), \qquad \frac{FC}{FB'} = \frac{PC}{PB'} \quad (2).$$

Mà từ câu 1 có $\dfrac{PB}{PC'} = \dfrac{PC}{PB'}$ $(3)$, nên $\dfrac{EB}{EC'} = \dfrac{FC}{FB'}$ $(4)$. Kết hợp $(4)$ với $\triangle BHC' \sim \triangle CHB'$ $(5)$, suy ra $E, H, F$ thẳng hàng và $\dfrac{PE}{PF} = \dfrac{HE}{HF}$. Vậy $PH$ là phân giác của $\widehat{EPF}$, nên $PH$ đi qua điểm chính giữa cung $EF$ không chứa $A$ của đường tròn $(O')$.

Mặt khác, $\triangle AEF$ cân tại $A$ nên $AO'$ cũng là phân giác góc $\widehat{EAF}$ và đi qua chính điểm chính giữa cung $EF$ đó. Vậy giao điểm $K = AO' \cap PH$ thuộc đường tròn ngoại tiếp $\triangle AEF$, hay tứ giác $PEKF$ nội tiếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/de-ha-noi-bai4-hinh-2.svg' | relative_url }}" alt="Hình vẽ Bài 4.3 Đề thi vào lớp 10 chuyên Hà Nội 2016–2017">
  <figcaption>Bài 4 — Hình 2</figcaption>
</figure>

**3)** Gọi $D$ là điểm chính giữa cung $BC$ không chứa $A$ của $(O)$, và $Q$ là điểm đối xứng của $D$ qua $BC$. Khi đó tứ giác $BHQC$ nội tiếp nên $\widehat{HBQ} = \widehat{HCQ}$. Gọi $E' = HQ \cap AB$, ta có $\widehat{BHE'} = \widehat{QCB}$. Từ các hệ thức $\widehat{QHC} = \widehat{QBC}$, $\widehat{QHC} = \widehat{E'HC'}$ và $\widehat{QBC} = \widehat{QCB}$, suy ra $\widehat{BHE'} = \widehat{C'HE'}$. Vậy $HE'$ là phân giác $\widehat{BHC'}$, suy ra $E' \equiv E$, tức $Q \in EF$.

Do $DQ$ là phân giác $\widehat{BDC}$ nên $\widehat{QDB} = \dfrac{180^\circ - \widehat{A}}{2} = \widehat{AEF}$, suy ra tứ giác $BDQE$ nội tiếp. Từ đó:

$$\widehat{BED} = \widehat{BQD} = 90^\circ - \frac{\widehat{A}}{2} \Rightarrow \widehat{AEO'} + \widehat{BED} = 90^\circ \Rightarrow O'E \perp DE.$$

Suy ra $DE$ là tiếp tuyến của $(O')$. Tương tự $DF$ cũng là tiếp tuyến của $(O')$. Như vậy hai tiếp tuyến tại $E$ và $F$ của $(O')$ cắt nhau tại $D \in (O)$ (đpcm).

---

### Bài 5
Không mất tính tổng quát, giả sử tất cả các số đều nguyên dương và không cùng chẵn (bằng cách chia hết cho lũy thừa của $2$ nếu cần). Gọi $S$ là tổng của $2017$ số đã cho. Xét hai trường hợp:

- **Trường hợp 1:** $S$ chẵn. Khi đó các số không thể đều lẻ (vì có $2017$ số), nên có ít nhất một số chẵn và ít nhất một số lẻ. Suy ra tồn tại hai số đứng cạnh nhau khác tính chẵn lẻ. Bỏ đi hai số này, tổng của $2015$ số còn lại là số lẻ nên không thể chia thành hai nhóm có tổng bằng nhau.
- **Trường hợp 2:** $S$ lẻ. Vì $2017$ lẻ nên các số trên vòng tròn không thể chẵn–lẻ xen kẽ nhau hoàn toàn; do đó tồn tại hai số đứng cạnh nhau có cùng tính chẵn lẻ. Tổng hai số này là số chẵn, nên khi bỏ chúng đi, tổng $2015$ số còn lại vẫn là số lẻ và không thể chia thành hai nhóm có tổng bằng nhau.

Vậy trong mọi trường hợp đều tồn tại hai số đứng cạnh nhau thỏa mãn yêu cầu bài toán.
