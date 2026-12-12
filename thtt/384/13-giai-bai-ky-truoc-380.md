---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 380)"
issue: 384
issue_title: "Toán học và Tuổi trẻ — Số 384 (06/2009)"
section: "Giải bài kì trước"
author: "Ban Biên tập & Cộng tác viên"
magazine_pages: "18–26"
lang: vi
permalink: /thtt/384/13-giai-bai-ky-truoc-380/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Biểu trưng Giải bài kì trước">
</figure>

## Bài T1/380 *(in trên báo là T1/379)*

**Đề bài.** Cho
$$A = \frac{1}{5} - \frac{1}{7} + \frac{1}{17} - \frac{1}{31} + \frac{1}{65} - \frac{1}{127}.$$
Hãy so sánh $A$ với $\dfrac{1}{6}$.

**Lời giải.**

*Cách 1.* Biến đổi:
$$A = \frac{26}{130} - \frac{18}{126} + \frac{8}{136} - \frac{4}{124} + \frac{2}{130} - \frac{1}{127}.$$
So sánh từng mẫu số với $130$, ta có
$$A < \frac{26}{130} - \frac{18}{130} + \frac{8}{130} - \frac{4}{130} + \frac{2}{130} - \frac{1}{130} = \frac{13}{130} = \frac{1}{10}.$$
Do đó $A < \dfrac{1}{6}$.

*Cách 2.* Biến đổi:
$$A = \frac{20}{100} - \frac{14}{98} + \frac{6}{102} - \frac{3}{93} + \frac{2}{130} - \frac{1}{127}.$$
Từ đó
$$A < \frac{20}{100} - \frac{14}{100} + \frac{6}{100} - \frac{3}{100} + \frac{1}{130} = \frac{9}{100} + \frac{1}{130} < \frac{9}{100} + \frac{1}{100} = \frac{1}{10}.$$
Suy ra $A < \dfrac{1}{6}$. $\square$

*Nhận xét.* Cả hai cách đều cho kết quả chặt hơn là $A < \dfrac{1}{10}$. Một số bạn ước lượng sáu số hạng lần lượt bằng $\dfrac{2}{8}, \dfrac{1}{8}, \dfrac{2}{32}, \dfrac{1}{32}, \dfrac{2}{128}, \dfrac{1}{128}$ cũng dẫn tới $A < \dfrac{1}{6}$. Nhiều bạn lớp 6 ở Phú Thọ, Vĩnh Phúc, Hải Phòng, Nghệ An, Hà Tĩnh, Bình Định, Quảng Ngãi, Ninh Thuận có lời giải gọn (tiêu biểu: Nguyễn Thu Phương, Trần Lê Lan Chi, Phạm Hương Giang, Trần Thị Thu Hằng, Thân Ngọc Phương Chi, Đặng Trường Vũ, Nguyễn Thế Phong, Trần Đạo Nghĩa, ...). — *VIỆT HẢI*

## Bài T2/380

**Đề bài.** Cho tam giác $ABC$ cân tại $C$ có $\widehat{ACB} = 100^\circ$. Điểm $M$ thuộc tia $CA$ sao cho $CM = AB$. Tìm số đo của góc $\widehat{CMB}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/figures/13-t2-380.svg' | relative_url }}" alt="Hình vẽ lời giải bài T2/380">
  <figcaption>Hình minh họa bài T2/380.</figcaption>
</figure>

**Lời giải.** Dựng tam giác đều $MCC'$ sao cho $C$ và $C'$ khác phía đối với đường thẳng $AB$. Ta có $\widehat{C_1} = 60^\circ$, suy ra $\widehat{C_2} = 100^\circ - 60^\circ = 40^\circ = \widehat{A_1} = \widehat{B_1}$.

Xét $\triangle CAB$ và $\triangle BCC'$ có $CA = BC$, $\widehat{A_1} = \widehat{C_2} = 40^\circ$, $AB = CM = CC'$, nên $\triangle CAB = \triangle BCC'$ (c.g.c).

Suy ra $BC = BC'$, do đó $C'$ đối xứng với $C$ qua đường thẳng $MB$. Vì vậy $MB$ là phân giác của góc $\widehat{CMC'} = 60^\circ$, suy ra $\widehat{M_1} = \widehat{M_2} = 30^\circ$, hay $\widehat{CMB} = 30^\circ$. $\square$

*Nhận xét.* Bài toán có nhiều cách dựng hình phụ (có thể dựng tam giác đều trên cạnh $AB$ hoặc cạnh $BC$); cần nêu rõ vị trí nửa mặt phẳng của điểm dựng thêm. Nhiều bạn lớp 7 ở Phú Thọ, Bắc Giang, Vĩnh Phúc, Hà Nội, Nam Định, Hải Dương, Hải Phòng, Thanh Hóa, Nghệ An, Phú Yên, Quảng Nam, Quảng Ngãi, Bình Định giải đúng và gọn (tiêu biểu: Vũ Tuấn Linh, Hoàng Thu Vân, Nguyễn Mai Phương, Dương Tú Anh, Bùi Vũ Việt Hà, Trần Xuân Thắng, Phạm Hương Giang, Nguyễn Thị Minh Tâm, Trần Thị Diệu Linh, Trương Minh Vũ, Phạm Đình Chí Nguyên, Đào Duy Khoa, ...). — *NGUYỄN XUÂN BÌNH*

## Bài T3/380

**Đề bài.** Tìm tất cả các bộ ba số nguyên $(x; y; z)$ thỏa mãn hệ phương trình
$$\begin{cases} y^3 = x^3 + 2x^2 + 1 & (1) \\ xy = z^2 + 2 & (2) \end{cases}$$

**Lời giải.** Vì $2x^2 + 1 > 0$ nên từ $(1)$ ta có $y^3 > x^3 \Leftrightarrow y > x$.

Do $x, y \in \mathbb{Z}$ nên $y \ge x + 1$, suy ra
$$y^3 \ge (x+1)^3 \Leftrightarrow x^3 + 2x^2 + 1 \ge x^3 + 3x^2 + 3x + 1 \Leftrightarrow x^2 + 3x \le 0 \Leftrightarrow -3 \le x \le 0.$$
Vì $x \in \mathbb{Z}$ nên $x \in \{-3; -2; -1; 0\}$.

Mặt khác từ $(2)$ ta có $xy = z^2 + 2 > 0$, nên $x$ và $y$ cùng dấu. Thử từng giá trị của $x$ vào $(1)$ ta chỉ tìm được cặp $(x; y) = (-3; -2)$ thỏa mãn. Thay vào $(2)$ được $z^2 = 4 \Leftrightarrow z = \pm 2$.

Vậy các bộ ba số nguyên $(x; y; z)$ cần tìm là $(-3; -2; -2)$ và $(-3; -2; 2)$. $\square$

*Nhận xét.* Các bạn có lời giải đúng và gọn: Nguyễn Hữu Dũng (Bắc Ninh), Võ Duy Văn, Cao Xuân Bang (Nghệ An), Cao Thanh Hà (Kon Tum), Nguyễn Kim, Nguyễn Anh Thư (Quảng Trị), Trần Quang Minh (Bạc Liêu). — *TRẦN HỮU NAM*

## Bài T4/380

**Đề bài.** Tìm hai số $x, y$ thỏa mãn các điều kiện:
$$x > 1,\quad 0 < y < 1,\quad x + y \le \sqrt{5},\quad \frac{1}{x} + \frac{1}{y} \le \sqrt{5},\quad \frac{x}{x+1} + \frac{y}{1-y} \le \sqrt{5}.$$

**Lời giải.**
- Từ $x > 1$, $0 < y < 1$ và $x + y \le \sqrt{5}$ suy ra $1 < x \le \sqrt{5} - y$, nên $\dfrac{1}{x} \ge \dfrac{1}{\sqrt{5}-y}$. Do đó
$$\frac{1}{\sqrt{5}-y} + \frac{1}{y} \le \frac{1}{x} + \frac{1}{y} \le \sqrt{5}.$$
Biến đổi bất đẳng thức đầu–cuối (với $0 < y < 1 < \sqrt{5}$) ta được
$$y^2 - \sqrt{5}y + 1 \le 0 \Leftrightarrow \frac{\sqrt{5}-1}{2} \le y \le \frac{\sqrt{5}+1}{2}. \tag{1}$$

- Đặt $a = 1 + \dfrac{1}{x}$ và $b = \dfrac{1}{y} - 1$. Từ giả thiết $x > 1$, $0 < y < 1$, $\dfrac{1}{x} + \dfrac{1}{y} \le \sqrt{5}$ và $\dfrac{x}{x+1} + \dfrac{y}{1-y} \le \sqrt{5}$ ta suy ra $a > 1$, $b > 0$, đồng thời
$$a + b = \frac{1}{x} + \frac{1}{y} \le \sqrt{5}, \qquad \frac{1}{a} + \frac{1}{b} = \frac{x}{x+1} + \frac{y}{1-y} \le \sqrt{5}.$$
Hoàn toàn tương tự bước trên, ta suy ra
$$\frac{\sqrt{5}-1}{2} \le b \le \frac{\sqrt{5}+1}{2} \Leftrightarrow \frac{\sqrt{5}-1}{2} \le \frac{1}{y} - 1 \le \frac{\sqrt{5}+1}{2} \Leftrightarrow \frac{3-\sqrt{5}}{2} \le y \le \frac{\sqrt{5}-1}{2}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $y = \dfrac{\sqrt{5}-1}{2}$.

Khi đó:
$$x \le \sqrt{5} - y = \sqrt{5} - \frac{\sqrt{5}-1}{2} = \frac{\sqrt{5}+1}{2}, \tag{3}$$
và
$$\frac{1}{x} \le \sqrt{5} - \frac{1}{y} = \sqrt{5} - \frac{2}{\sqrt{5}-1} = \frac{\sqrt{5}-1}{2} \Rightarrow x \ge \frac{\sqrt{5}+1}{2}. \tag{4}$$

Từ $(3)$ và $(4)$ suy ra $x = \dfrac{\sqrt{5}+1}{2}$. Thử lại thỏa mãn.

Vậy $x = \dfrac{\sqrt{5}+1}{2}$, $y = \dfrac{\sqrt{5}-1}{2}$. $\square$

*Nhận xét.* Bạn Phạm Huy Hoàng (8A5, THCS Giảng Võ, Hà Nội) đã chứng minh kết quả tổng quát: nếu $x > 1, 0 < y < 1, x+y \le \sqrt{5}, \frac{1}{x}+\frac{1}{y} \le \sqrt{5}$ thì $\frac{x}{x+1}+\frac{y}{1-y} \ge \sqrt{5}$, đẳng thức khi $x = \frac{\sqrt{5}+1}{2}, y = \frac{\sqrt{5}-1}{2}$. Các bạn có lời giải ngắn gọn, chặt chẽ khác: Phạm Mỹ Linh (Vĩnh Phúc), Phan Nguyễn Thanh Sơn (Nghệ An), Lê Như Ngọc, Nguyễn Danh Nhân (Bình Định), Nguyễn Văn Hải Như (Quảng Trị). — *PHẠM THỊ BẠCH NGỌC*

## Bài T5/380

**Đề bài.** Cho hình thang cân $ABCD$ nội tiếp trong đường tròn $(O_1; R)$ và ngoại tiếp đường tròn $(O_2; r)$. Gọi $d = O_1O_2$. Chứng minh bất đẳng thức
$$\frac{1}{r^2} \ge \frac{2}{R^2 + d^2}.$$
Đẳng thức xảy ra khi nào?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/figures/13-t5-380.svg' | relative_url }}" alt="Hình vẽ lời giải bài T5/380">
  <figcaption>Hình minh họa bài T5/380.</figcaption>
</figure>

**Lời giải.** Vì $ABCD$ là hình thang cân nên $O_1, O_2$ nằm trên trục đối xứng $MN$ của hình thang (với $M, N$ lần lượt là trung điểm các đáy $AB, CD$).

Do $\widehat{BAO_2} + \widehat{CDO_2} = \dfrac{1}{2}(\widehat{BAD} + \widehat{ADC}) = 90^\circ$ nên $\triangle AMO_2 \sim \triangle O_2ND$, suy ra
$$\frac{AM}{O_2N} = \frac{MO_2}{ND} \Rightarrow AM \cdot DN = O_2M \cdot O_2N = r^2.$$

Áp dụng định lí Pythagore cho hai tam giác vuông $AMO_1$ và $DNO_1$ (với $MO_1, NO_1$ là $r+d$ và $r-d$ theo một thứ tự nào đó):
$$\begin{aligned}
2R^2 &= AO_1^2 + O_1D^2 = AM^2 + MO_1^2 + DN^2 + NO_1^2 \\
&= AM^2 + DN^2 + (r+d)^2 + (r-d)^2 \\
&\ge 2AM\cdot DN + 2(r^2 + d^2) = 4r^2 + 2d^2.
\end{aligned}$$

Suy ra $R^2 - d^2 \ge 2r^2 \Rightarrow \dfrac{1}{r^2} \ge \dfrac{2}{R^2 - d^2}$ $(*)$.

Bất đẳng thức $(*)$ còn mạnh hơn bất đẳng thức đề bài yêu cầu. Đẳng thức trong đề bài xảy ra khi và chỉ khi $AM = DN$ và $d = 0$, tức là $ABCD$ là hình vuông (lúc này $O_1 \equiv O_2$). $\square$

*Nhận xét.* Còn có thể chứng minh hệ thức $\dfrac{1}{r^2} = \dfrac{1}{(R+d)^2} + \dfrac{1}{(R-d)^2}$ rồi suy ra điều phải chứng minh. Các bạn có lời giải tốt: Nguyễn Thế Bảo, Lê Văn Tú, Lê Tuấn Anh (Vĩnh Phúc), Trần Đại Dương, Phan Nguyễn Thanh Sơn, Trương Thị Minh Nguyệt, Nguyễn Văn Thắng (Nghệ An), Phạm Quốc Việt (Quảng Ngãi), Nguyễn Kim (Quảng Trị), Vũ Ngọc Cương (Khánh Hòa), Phạm Trung Hiếu (Đắk Lắk). — *PHAN THỊ MINH NGUYỆT*
