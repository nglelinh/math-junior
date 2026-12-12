---
layout: thtt_article
title: "Hướng dẫn giải Đề thi tuyển sinh vào lớp 10 trường THPT chuyên Phan Bội Châu, Nghệ An năm học 2017 – 2018"
slug: 02-huong-dan-giai-de-thi-tuyen-sinh-lop-10-thpt-chuyen-phan-boi-chau-nghe-an-2017-2018
section: "Hướng dẫn giải đề thi"
author: "Mai Xuân Vinh (Sở GD–ĐT Nghệ An) giới thiệu"
issue: 486
month: "12"
year: 2017
magazine_pages: "4–5"
pages: [6, 7]
lang: vi
permalink: /thtt/486/02-huong-dan-giai-de-thi-tuyen-sinh-lop-10-thpt-chuyen-phan-boi-chau-nghe-an-2017-2018/
---

### Câu 1

a) ĐK: $x \ge 4$.

$$3x + 7\sqrt{x - 4} = 14\sqrt{x + 4} - 20 \Leftrightarrow 3x + 20 - 7(2\sqrt{x + 4} - \sqrt{x - 4}) = 0$$

$$\Leftrightarrow (3x + 20)\left(1 - \frac{7}{2\sqrt{x + 4} + \sqrt{x - 4}}\right) = 0 \Leftrightarrow \left[\begin{array}{l} x = -\dfrac{20}{3} \text{ (loại)} \\ 2\sqrt{x + 4} + \sqrt{x - 4} = 7 \quad (*) \end{array}\right.$$

$$(*) \Leftrightarrow 2(\sqrt{x + 4} - 3) + (\sqrt{x - 4} - 1) = 0 \Leftrightarrow (x - 5)\left[\frac{2}{\sqrt{x + 4} + 3} + \frac{1}{\sqrt{x - 4} + 1}\right] = 0 \Leftrightarrow x = 5 \text{ (thỏa mãn)}.$$

b) Từ hệ suy ra $6x + 4y + 2 - (6y + 4x - 2) = (x + 1)^2 - (y - 1)^2 \Leftrightarrow (x - y + 2)(x + y - 2) = 0 \Leftrightarrow \left[\begin{array}{l} y = x + 2 \quad (1) \\ y = 2 - x \quad (2) \end{array}\right.$

- Thế (1) vào PT thứ nhất suy ra $\left[\begin{array}{l} x = -1 \Rightarrow y = 1 \\ x = 9 \Rightarrow y = 11 \end{array}\right.$
- Thế (2) vào PT thứ nhất suy ra $\left[\begin{array}{l} x = 3 \Rightarrow y = -1 \\ x = -3 \Rightarrow y = 5 \end{array}\right.$

Vậy $(-1; 1), (9; 11), (3; -1), (-3; 5)$ là nghiệm.

### Câu 2

Áp dụng bổ đề: Với mọi số tự nhiên $n$ ta có $0 \le S(n) \le n$.
- Nếu $n = 0$ thì không thỏa mãn bài toán.
- Nếu $1 \le n \le 2016$ thì $(n - 1)(n - 2016) \le 0 \Rightarrow n^2 - 2017n + 2016 \le 0 \Rightarrow n^2 - 2017n + 10 < n^2 - 2017n + 2016 \le 0 \Rightarrow S(n) < 0$ (vô lí).
- Nếu $n = 2017$ thì thỏa mãn.
- Nếu $n > 2017 \Rightarrow n - 2017 \ge 1 \Rightarrow n^2 - 2017n \ge n$. Do đó $n^2 - 2017n + 10 > n \Rightarrow S(n) > n$ (vô lí).

Vậy $n = 2017$ là giá trị cần tìm.

### Câu 3

Áp dụng BĐT Cauchy:
$$\left(\frac{a}{a + b}\right)^2 + \frac{1}{4} \ge \frac{a}{a + b}; \quad (1) \qquad \left(\frac{b}{b + c}\right)^2 + \frac{1}{4} \ge \frac{b}{b + c}; \quad (2)$$
$$\left(\frac{c}{c + a}\right)^2 + \frac{1}{4} \ge \frac{c}{c + a} \Rightarrow 4\left(\frac{c}{c + a}\right)^2 + 1 \ge \frac{4c}{c + a}. \quad (3)$$

Cộng (1), (2) và (3) ta được:
$$\left(\frac{a}{a + b}\right)^2 + \left(\frac{b}{b + c}\right)^2 + 4\left(\frac{c}{c + a}\right)^2 \ge \frac{a}{a + b} + \frac{b}{b + c} + \frac{4c}{c + a} - \frac{3}{2}. \quad (*)$$

Áp dụng bổ đề: Với $x, y > 0$ và $xy \ge 1$ thì $\dfrac{1}{1 + x} + \dfrac{1}{1 + y} \ge \dfrac{2}{1 + \sqrt{xy}} \Leftrightarrow (\sqrt{x} - \sqrt{y})^2(\sqrt{xy} - 1) \ge 0$. Do đó
$$\frac{a}{a + b} + \frac{b}{b + c} = \frac{1}{1 + \dfrac{b}{a}} + \frac{1}{1 + \dfrac{c}{b}} \ge \frac{2}{1 + \sqrt{\dfrac{c}{a}}}.$$

Từ $(*)$, ta cần chứng minh
$$\frac{a}{a + b} + \frac{b}{b + c} + \frac{4c}{c + a} - \frac{3}{2} \ge \frac{2}{1 + \sqrt{\dfrac{c}{a}}} + \frac{4}{1 + \dfrac{a}{c}} - \frac{3}{2} \ge \frac{3}{2}. \quad (**)$$

Đặt $t = \sqrt{\dfrac{a}{c}} \Rightarrow 0 < t \le 1$ nên ta có $(**) \Leftrightarrow \dfrac{2t}{1 + t} + \dfrac{4}{1 + t^2} - \dfrac{3}{2} \ge \dfrac{3}{2} \Leftrightarrow (t - 1)(t^2 + 4t + 1) \le 0$. Dấu đẳng thức xảy ra khi $a = b = c$.

### Câu 4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-09-phan-boi-chau-cau4.svg' | relative_url }}" alt="Hình minh họa Câu 4 Đề thi chuyên Phan Bội Châu">
  <figcaption>Hình minh họa Câu 4</figcaption>
</figure>

a) Ta có $\triangle MDA \backsim \triangle MBD$ (g.g) $\Rightarrow \dfrac{AD}{BD} = \dfrac{MA}{MD}$ (1) và $\triangle MCA \backsim \triangle MBC$ (g.g) $\Rightarrow \dfrac{AC}{BC} = \dfrac{MA}{MC}$ (2).

Từ (1), (2) và kết hợp với $MD = MC$, ta có: $\dfrac{AD}{BD} = \dfrac{AC}{BC}$ (3) $\Rightarrow AC \cdot BD = AD \cdot BC$.

b) Gọi $I = CD \cap EF$. Ta có $ABFE$ là tứ giác nội tiếp $\Rightarrow \widehat{BFE} = \widehat{BAC} = \widehat{BDC} \Rightarrow IFDB$ là tứ giác nội tiếp $\Rightarrow \widehat{FIB} = \widehat{FDB} = \widehat{ACB} \Rightarrow \triangle FIB \backsim \triangle ACB$ (g.g) $\Rightarrow \dfrac{IF}{BI} = \dfrac{CA}{CB}$ (4).

Mặt khác $\triangle BDA \backsim \triangle BIE$ (g.g) $\Rightarrow \dfrac{EI}{BI} = \dfrac{DA}{DB}$ (5).

Từ (3), (4) và (5) ta có $\dfrac{IF}{BI} = \dfrac{IE}{BI} \Rightarrow IF = IE$. Vậy $CD$ đi qua trung điểm của $EF$.

c) Gọi $P, H$ lần lượt là giao điểm của $OO'$ với $CD$ và $AB$; $K$ là giao điểm của $CD$ với $O'M$.

$OO' \perp AB, O'M \perp CD \Rightarrow \triangle O'HM \backsim \triangle O'KP$ (g.g) $\Rightarrow \dfrac{O'H}{O'K} = \dfrac{O'M}{O'P} \Rightarrow O'H \cdot O'P = O'K \cdot O'M = O'B^2 \Rightarrow \dfrac{O'H}{O'B} = \dfrac{O'B}{O'P} \Rightarrow \triangle HO'B \backsim \triangle BO'P$ (c.g.c) $\Rightarrow \widehat{O'BP} = \widehat{O'HB} = 90^\circ \Rightarrow BP$ là tiếp tuyến của $(O')$. Tương tự $AP$ cũng là tiếp tuyến của $(O')$. Từ đó suy ra $P$ là điểm cố định.

Qua $B$ kẻ tiếp tuyến với $(O)$, tiếp tuyến này cắt $EF$ tại $Q$ suy ra đường thẳng $BQ$ cố định (6).

Ta có $\widehat{QBF} = \widehat{QEB} = \widehat{BAF} = \widehat{PBD}$; $\widehat{BFQ} = \widehat{BDP} \Rightarrow \triangle BDP \backsim \triangle BFQ$ (g.g) $\Rightarrow \widehat{BPD} = \widehat{BQF} \Rightarrow BPIQ$ là tứ giác nội tiếp $\Rightarrow \widehat{BPQ} = \widehat{BIQ} = \widehat{BDF} = \widehat{BCA} = \widehat{BO'O}$.

Mặt khác $\widehat{O'BO} = \widehat{QBP} \; (= 90^\circ + \widehat{OBP})$, do đó $\triangle PBQ \backsim \triangle O'BO$ (g.g) $\Rightarrow \dfrac{BQ}{BO} = \dfrac{BP}{O'B} \Rightarrow BQ = \dfrac{BP \cdot BO}{O'B}$ (không đổi) (7).

Từ (6) và (7) suy ra $Q$ là điểm cố định. Vậy $EF$ luôn đi qua điểm cố định $Q$ khi $M$ thay đổi.

### Câu 5

Vẽ đường tròn $(C)$ tâm $O$, bán kính bằng $20$ đơn vị *(lưu ý: trong bài in viết bán kính $21$ đơn vị, $S = 441\pi$; để hình tròn bán kính $1$ nằm trọn trong $(O)$ bán kính $21$, tâm của nó cần nằm trong hình tròn bán kính $20$ có diện tích $400\pi > 399\pi$)*.

Vẽ các đường tròn $(C_1), (C_2), \dots, (C_{399})$ có tâm $A_1, A_2, \dots, A_{399}$, bán kính bằng $1$ đơn vị. Khi đó tổng diện tích của $399$ hình tròn này là $S' = 399\pi < S$. Do đó $399$ hình tròn này không phủ hết hình tròn $(C)$. Suy ra có vô số điểm $B_1, B_2, \dots, B_n, \dots$ nằm trong $(C)$ nhưng không thuộc bất kì hình tròn nào trong $399$ hình tròn $(C_1), (C_2), \dots, (C_{399})$. Các hình tròn tâm $B_1, B_2, \dots, B_n, \dots$ bán kính $1$ đơn vị luôn nằm trong $(O)$ nhưng không chứa điểm nào trong $399$ điểm $A_1, A_2, \dots, A_{399}$.
