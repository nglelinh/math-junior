---
layout: thtt_article
title: "Giải bài kỳ trước (Các bài của Số 483)"
slug: 10-giai-bai-ky-truoc-483
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 487
month: "01"
year: 2018
magazine_pages: "26–34"
pages: [28, 29, 30, 31, 32, 33, 34, 35, 36]
lang: vi
permalink: /thtt/487/10-giai-bai-ky-truoc-483/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/483
*Tìm tất cả các chữ số $a, b, c$ sao cho các số $\overline{abc}, \overline{acb}, \overline{bac}, \overline{bca}, \overline{cab}, \overline{cba}$ đều là các số nguyên tố.*

**Lời giải.** Các số đang xét $n$ có ba chữ số nên nhỏ hơn $1000$, nếu $n$ là hợp số thì nó có ước số nguyên tố nhỏ nhất là $p$ và có dạng $n = pd$ với $p \le d$, do đó $p^2 \le pd < 1000$, suy ra $p \le 31$. Ta cần loại đi các hợp số gồm ba chữ số là bội của một trong các số $2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31$.

- Các chữ số $a, b, c$ không thể là số chẵn vì lúc đó $n$ là bội của $2$.
- Các chữ số $a, b, c$ không thể là $5$ vì lúc đó $n$ là bội của $5$.

Từ đó các chữ số $a, b, c$ chỉ có thể lấy giá trị là các số $1, 3, 7, 9$.

- Tổng các chữ số $a + b + c$ không thể là bội của $3$ vì lúc đó $n$ là bội của $3$, từ đó ta loại bỏ các số $\overline{aaa}$, $117, 171, 711$; $177, 717, 771$; $339, 393, 939$ và $399, 939, 993$. Các số còn lại cần xét là: $113, 119, 133, 137, 139, 179, 199, 337, 377, 379, 779, 799$ và các hoán vị của chúng, tức là đổi vị trí các chữ số của chúng.

Để xét số $n$ có chia hết cho mỗi số nguyên tố $7, 11$ hay không, ta sử dụng các dấu hiệu chia hết dưới đây để tính toán đơn giản hơn.

- $n = \overline{abc} = 100a + 10b + c = 7(14a + b) + 2a + 3b + c$ chia hết cho $7$ khi và chỉ khi $2a + 3b + c$ chia hết cho $7$. Từ đó loại bỏ được các số $119 = 7\cdot 17$; $133 = 7\cdot 19$; $371 = 7\cdot 53$; $791 = 7\cdot 113$; $931 = 7\cdot 133$; $973 = 7\cdot 139$ và các hoán vị của chúng.
- $n = \overline{abc} = 100a + 10b + c = 11(9a + b) + a - b + c$ chia hết cho $11$ khi và chỉ khi $a - b + c$ chia hết cho $11$. Từ đó loại bỏ được các số $737 = 11\cdot 67$; $979 = 11\cdot 89$ và các hoán vị của chúng.
- Khi chia cho $19$ có $779 = 19\cdot 41$, loại bỏ được $797$ và $977$.

Kiểm tra tiếp ta thu được các số sau là số nguyên tố: $113, 131, 311$; $199, 919, 991$; $337, 373, 733$ là các số nguyên tố. $\square$

*Nhận xét.* Các bạn có thể tra Bảng các số nguyên tố để cho kết quả, tuy nhiên yêu cầu khi ra đề này là muốn các bạn sử dụng các dấu hiệu chia hết nêu trên để tính toán đơn giản hơn. Có thể xét dấu hiệu chia hết cho $13, 17, 19$ tương tự như thế. Chỉ có bạn *Tạ Kim Nam Tuấn*, 6A2, THCS Yên Lạc, Yên Lạc, Vĩnh Phúc cho đáp án đúng, trong đó có sử dụng các dấu hiệu chia hết cho $2, 3, 5$.

*VIỆT HẢI*

## Bài T2/483
*Cho tam giác $XYZ$ vuông tại $X$ ($XY < XZ$), kẻ $XU$ vuông góc với $YZ$. Gọi $P$ là trung điểm của $YU$. Lấy điểm $K$ thuộc nửa mặt phẳng bờ $YZ$ không chứa điểm $X$ sao cho $KZ$ vuông góc với $XZ$ và $XY = 2KZ$. Qua $Y$ kẻ đường thẳng $d$ song song với $XU$, $d$ cắt đường thẳng $KP$ tại $V$. $T$ là giao điểm của đường thẳng $XP$ và đường thẳng $d$. Chứng minh rằng $\widehat{VTK} = \widehat{XKZ} + \widehat{VXY}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-10-t2-483.svg' | relative_url }}" alt="Hình vẽ Bài T2/483">
</figure>

**Lời giải.** Gọi $M$ là trung điểm của $XU$, khi đó ta có: $MP \parallel XY$ và $MP = \dfrac{1}{2}XY = ZK$ mà $XY \perp XZ$

$$\Rightarrow MP \perp XZ \Rightarrow M \text{ là trực tâm } \triangle PXZ$$

$$\Rightarrow MZ \perp XP.$$

Mặt khác: $\triangle KZM = \triangle MPK$ (c.g.c) nên $\widehat{ZMK} = \widehat{MKP} \Rightarrow MZ \parallel KP$. Do đó $KP \perp XP$.

Vì $\triangle TYP = \triangle XUP$ (g.c.g) $\Rightarrow PX = PT \Rightarrow VK$ là trung trực của $XT$ suy ra

$$\widehat{VTK} = \widehat{VXK} = \widehat{KXY} + \widehat{VXY}.$$

Mà $\widehat{KXY} = \widehat{XKZ}$ (so le trong). Vậy $\widehat{VTK} = \widehat{XKZ} + \widehat{VXY}$. $\square$

*Nhận xét.* Các bạn đều có lời giải tương tự như trên xin được chúc mừng các bạn: **Quãng Ngãi:** *Nguyễn Trung Phú, Lê Tuấn Kiệt*, 7A, *Phạm Đình Tâm*, 8A, THCS Phạm Văn Đồng, Nghĩa Hành, *Võ Thị Hồng Thu*, 7B, THCS Nghĩa Mỹ, Tư Nghĩa. **Hà Nội:** *Hoàng Lê Bích Ngọc*, 7A, THCS Thái Thịnh, Quận Đống Đa.

*NGUYỄN THỊ TRƯỜNG*

## Bài T3/483
*Có ba người tới mua cừu của ông An. Người thứ nhất đòi mua $\dfrac{1}{a}$ số đàn cừu của ông, người thứ hai đòi mua $\dfrac{1}{b}$ số đàn cừu của ông, người thứ ba đòi mua $\dfrac{1}{c}$ số đàn cừu của ông, sao cho thỏa mãn đồng thời ba yếu tố sau:*
*1) $a, b, c \in \mathbb{N}^*$ và $a < b < c$;*
*2) Số con cừu của mỗi người mua được phải là một số nguyên;*
*3) Sau khi bán xong, ông An còn dư lại $1$ con cừu.*
*Hỏi đàn cừu của ông An có thể có mấy con?*

**Lời giải.** Gọi số con trong đàn cừu của ông An là $x$ ($x \in \mathbb{N}^*$). Thì số con cừu người thứ nhất, người thứ hai và người thứ ba đòi mua lần lượt là $\dfrac{x}{a}, \dfrac{x}{b}, \dfrac{x}{c}$. Theo bài ra ta có phương trình

$$\frac{x}{a} + \frac{x}{b} + \frac{x}{c} + 1 = x \qquad (1)$$

với điều kiện $x \vdots a, x \vdots b, x \vdots c$ và $a < b < c \le x$.

Do $a < b < c \le x$ nên $\dfrac{1}{a} > \dfrac{1}{b} > \dfrac{1}{c} \ge \dfrac{1}{x}$.

Chia hai vế của $(1)$ cho $x$ ta được:

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{1}{x} = 1 \Rightarrow \frac{1}{a} < 1 < \frac{1}{a} + \frac{1}{a} + \frac{1}{a} + \frac{1}{a} = \frac{4}{a} \Rightarrow 1 < a < 4.$$

Vì $a \in \mathbb{N}^*$ nên $a = 2$ hoặc $a = 3$.

- Với $a = 2$ thì

$$\frac{1}{b} + \frac{1}{c} + \frac{1}{x} = \frac{1}{2} \Rightarrow \frac{1}{b} < \frac{1}{2} < \frac{1}{b} + \frac{1}{b} + \frac{1}{b} = \frac{3}{b} \Rightarrow 2 < b < 6.$$

Do $b \in \mathbb{N}^*$ nên $b \in \{3, 4, 5\}$.
  + Nếu $b = 3$ thì $\dfrac{1}{c} + \dfrac{1}{x} = \dfrac{1}{6} \Rightarrow \dfrac{1}{6} \le \dfrac{1}{c} + \dfrac{1}{c} = \dfrac{2}{c} \Rightarrow 6 < c \le 12$. Và ta có $c \in \mathbb{N}^*$ nên $c \in \{7, 8, 9, 10, 11, 12\}$.
    - Với $c = 7$ thì $\dfrac{1}{7} + \dfrac{1}{x} = \dfrac{1}{6} \Leftrightarrow x = 42$ (thỏa mãn);
    - Với $c = 8$ thì $\dfrac{1}{8} + \dfrac{1}{x} = \dfrac{1}{6} \Leftrightarrow x = 24$ (thỏa mãn);
    - Với $c = 9$ thì $\dfrac{1}{9} + \dfrac{1}{x} = \dfrac{1}{6} \Leftrightarrow x = 18$ (thỏa mãn);
    - Với $c = 10$ thì $\dfrac{1}{10} + \dfrac{1}{x} = \dfrac{1}{6} \Leftrightarrow x = 15$, $\dfrac{x}{c} = \dfrac{3}{2} \notin \mathbb{N}^*$ (loại);
    - Với $c = 11$ thì $\dfrac{1}{11} + \dfrac{1}{x} = \dfrac{1}{6} \Leftrightarrow x = \dfrac{66}{5} \notin \mathbb{N}^*$ (loại);
    - Với $c = 12$ thì $\dfrac{1}{12} + \dfrac{1}{x} = \dfrac{1}{6} \Leftrightarrow x = 12$ (thỏa mãn).
  + Nếu $b = 4$ thì $\dfrac{1}{c} + \dfrac{1}{x} = \dfrac{1}{4} \Rightarrow \dfrac{1}{c} < \dfrac{1}{4} \le \dfrac{1}{c} + \dfrac{1}{c} = \dfrac{2}{c} \Rightarrow 4 < c \le 8$. Vì $c \in \mathbb{N}^*$ nên $c \in \{5, 6, 7, 8\}$.
    - Với $c = 5$ thì $\dfrac{1}{5} + \dfrac{1}{x} = \dfrac{1}{4} \Leftrightarrow x = 20$ (thỏa mãn);
    - Với $c = 6$ thì $\dfrac{1}{6} + \dfrac{1}{x} = \dfrac{1}{4} \Leftrightarrow x = 12$ (thỏa mãn);
    - Với $c = 7$ thì $\dfrac{1}{7} + \dfrac{1}{x} = \dfrac{1}{4} \Leftrightarrow x = \dfrac{28}{3} \notin \mathbb{N}^*$ (loại);
    - Với $c = 8$ thì $\dfrac{1}{8} + \dfrac{1}{x} = \dfrac{1}{4} \Leftrightarrow x = 8$ (thỏa mãn);
  + Nếu $b = 5$ thì $c > 5$ và $\dfrac{1}{c} + \dfrac{1}{x} = \dfrac{3}{10} \Rightarrow \dfrac{3}{10} \le \dfrac{1}{c} + \dfrac{1}{c} = \dfrac{2}{c} \Rightarrow 5 < c < \dfrac{20}{3}$. Vì $c \in \mathbb{N}^*$ nên $c = 6$, $\dfrac{1}{x} = \dfrac{3}{10} - \dfrac{1}{6} = \dfrac{2}{15} \Leftrightarrow x = \dfrac{15}{2} \notin \mathbb{N}^*$.

- Với $a = 3$ thì $b > 3$ và $\dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{x} = \dfrac{2}{3} \Rightarrow \dfrac{2}{3} < \dfrac{1}{b} + \dfrac{1}{b} + \dfrac{1}{b} = \dfrac{3}{b} \Rightarrow 3 < b < \dfrac{9}{2}$. Vì $b \in \mathbb{N}^*$ nên $b = 4$. Do đó $c > 4$ và $\dfrac{1}{c} + \dfrac{1}{x} = \dfrac{5}{12} \Rightarrow \dfrac{5}{12} < \dfrac{1}{c} + \dfrac{1}{c} = \dfrac{2}{c} \Rightarrow 4 < c < \dfrac{24}{5}$ (loại).

Tóm lại, ta có $6$ kết quả sau:

| Số con trong đàn cừu | $42$ con | $24$ con | $20$ con | $18$ con | $12$ con | $12$ con | $8$ con |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| $a$ | $2$ | $2$ | $2$ | $2$ | $2$ | $2$ | $2$ |
| $b$ | $3$ | $3$ | $4$ | $3$ | $3$ | $4$ | $4$ |
| $c$ | $7$ | $8$ | $5$ | $9$ | $12$ | $6$ | $8$ |

*Nhận xét.* Đây là bài toán giải phương trình tìm nghiệm nguyên dương có $4$ ẩn. Đa số các bạn giải theo cách trên. Một số bạn sử dụng tính chất chia hết để giới hạn miền nghiệm và cũng cho kết quả như trên. Tuy nhiên một số bạn quan niệm $a < b < c < x$ nên đã thiếu mất nghiệm $x = 8$ và $x = 12$. Tuyên dương các bạn sau có lời giải tốt: **Hà Nội:** *Lê Tuấn Tú*, 9T, THPT Dân Lập Lương Thế Vinh; *Nguyễn Đặng Nhật Minh*, 9C1, THCS Archimedes Academy; *Hoàng Lê Bích Ngọc*, 7A, THCS Thái Thịnh, Quận Đống Đa; **Vĩnh Phúc:** *Nguyễn Công Hải, Vũ Minh Khải*, 8A3, *Nguyễn Chí Công, Nguyễn Đăng Khoa, Lê Phương Lan, Tống Thu Hà*, 9A3, THCS Lâm Thao.

*PHẠM THỊ BẠCH NGỌC*

## Bài T4/483
*Cho đường tròn $(O)$ đường kính $AB$. Trên $(O)$ lấy điểm $C$ sao $CA < CB$. Trên đoạn $OB$ lấy điểm $E$ ($E$ khác $O$, $E$ khác $B$). $CE$ cắt lại đường tròn $(O)$ tại $D$. Qua $A$ kẻ đường thẳng song song với $BD$, cắt đường thẳng $BC$ tại $I$. Đường thẳng $OI$ và đường thẳng $CE$ cắt nhau tại $F$. Chứng minh $FA$ là tiếp tuyến của đường tròn $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-11-t4-483.svg' | relative_url }}" alt="Hình vẽ Bài T4/483">
</figure>

**Lời giải.** Gọi $H$ là trung điểm của $CD$, suy ra $OH \perp CD$. Vì $AB$ là đường kính đường tròn $(O)$ nên $BD \perp AD$, suy ra $AI \perp AD$ (do $AI \parallel BD$).

Xét hai tam giác $\triangle AIB$ và $\triangle CAD$ có $\widehat{IAB} = \widehat{ABD} = \widehat{ACD}$ và $\widehat{ABI} = \widehat{CDA}$, suy ra $\triangle AIB \sim \triangle CAD$.

Lại có $IO$ và $AH$ là hai trung tuyến tương ứng của $\triangle AIB$ và $\triangle CAD$, nên $\widehat{IOA} = \widehat{AHC}$. Do đó tứ giác $AOHF$ nội tiếp (dấu hiệu nhận biết).

Suy ra $\widehat{FAO} = \widehat{OHD} = 90^\circ$. Vậy $FA \perp AO$, nên $FA$ là tiếp tuyến của đường tròn $(O)$. $\square$

*Nhận xét.* Chỉ có ba bạn sau cho lời giải đúng: **Thanh Hoá:** *Đỗ Cao Bách Tùng*, 9B, THCS Trần Mai Ninh; *Thiều Đình Minh Hùng*, 9C, THCS Nhữ Bá Sỹ, Ttr. Bút Sơn, Hoằng Hoá; **Phú Thọ:** *Nguyễn Đăng Khoa*, 9A3, THCS Lâm Thao.

*NGUYỄN THANH HỒNG*

## Bài T5/483
*Cho các số thực $a, b, c$ thỏa mãn điều kiện $a + b + c = 3$ và $abc \ge -4$. Chứng minh rằng: $3(abc + 4) \ge 5(ab + bc + ca)$.*

**Lời giải.** Nếu $ab + bc + ca < 0$ thì

$$3(abc + 4) \ge 0 > 5(ab + bc + ca) \quad \text{(luôn đúng)}.$$

Nếu $ab + bc + ca \ge 0$ thì trong ba số $ab, bc, ca$ phải có ít nhất một số không âm, giả sử $ab \ge 0$ thì

$$0 \le ab + bc + ca \le \frac{(a + b)^2}{4} + c(a + b) = \frac{(3 - c)^2}{4} + c(3 - c)$$

$$\Rightarrow 3c^2 - 6c - 9 \le 0 \Rightarrow -1 \le c \le 3. \qquad (1)$$

Bất đẳng thức phải chứng minh tương đương với:

$$3(abc + 4) - 5(ab + bc + ca) \ge 0. \qquad (2)$$

Gọi vế trái của $(2)$ là $H$, ta có

$$H = (3c - 5)ab - 5c(a + b) + 12 = (3c - 5)ab - 5c(3 - c) + 12.$$

Hay $H = (3c - 5)ab + 5c^2 - 15c + 12$.

Ta phải chứng minh $H \ge 0$.

Nếu $3c - 5 \ge 0$ thì

$$H \ge 5c^2 - 15c + 12 = 5\left(c - \frac{3}{2}\right)^2 + \frac{3}{4} > 0.$$

Nếu $3c - 5 < 0$ thì

$$H = (3c - 5)ab + 5c^2 - 15c + 12 \ge (3c - 5)\frac{(a + b)^2}{4} + 5c^2 - 15c + 12 = (3c - 5)\frac{(3 - c)^2}{4} + 5c^2 - 15c + 12$$

$$\Rightarrow H \ge \frac{3}{4}(c + 1)(c - 1)^2 \ge 0 \quad \text{(do (1) nên } c + 1 \ge 0\text{)}.$$

Như vậy trong tất cả các trường hợp, ta có $H \ge 0$. Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} a = b; c = \pm 1 \\ a + b + c = 3 \end{cases} \Leftrightarrow \left[\begin{array}{l} a = b = c = 1 \\ a = b = 2; c = -1. \end{array}\right.$$

Bất đẳng thức trong đầu bài được chứng minh. $\square$

*Nhận xét.* Trong lời giải chỉ sử dụng bất đẳng thức quen thuộc $ab \le \dfrac{(a+b)^2}{4}$. Điều cơ bản trong trường hợp $ab + bc + ca \ge 0$ là biết giả thiết $ab \ge 0$, từ đó suy ra $-1 \le c \le 3$. Tuy nhiên đây là bài toán khó nên có rất ít bạn gửi bài giải. Các bạn sau đây có bài giải tốt: **Thanh Hóa:** *Phạm Anh Đức*, 9B, THCS Trần Mai Ninh, TP. Thanh Hóa; **Hà Nội:** *Lê Tuấn Tú*, 9T, THPT Dân Lập Lương Thế Vinh.

*NGUYỄN ANH DŨNG*

## Bài T6/483
*Giải và biện luận theo tham số $a$ hệ phương trình:*

$$\begin{cases} 2x(y^2 + a^2) = y(y^2 + 9a^2) \\ 2y(z^2 + a^2) = z(z^2 + 9a^2) \\ 2z(x^2 + a^2) = x(x^2 + 9a^2). \end{cases} \qquad (I)$$

**Lời giải.**
- Với $a = 0$, hệ $(I)$ tương đương với

$$\begin{cases} 2xy^2 = y^3 \\ 2yz^2 = z^3 \\ 2zx^2 = x^3 \end{cases} \Rightarrow 8x^3 y^3 z^3 = x^3 y^3 z^3 \Rightarrow xyz = 0.$$

Từ đó $(I) \Leftrightarrow x = y = z = 0$.

- Với $a \ne 0$, đặt $f(t) = \dfrac{t(t^2 + 9a^2)}{2(t^2 + a^2)}, t \in \mathbb{R}$. Suy ra

$$f'(t) = \frac{(t^2 - 3a^2)^2}{2(t^2 + a^2)^2} \ge 0, \quad \forall t \in \mathbb{R}.$$

Hơn nữa $f'(t)$ chỉ bằng $0$ tại hai điểm $t = \pm a\sqrt{3}$ nên $f$ là hàm đồng biến trên $\mathbb{R}$. Vì hệ không thay đổi khi ta hoán vị vòng quanh bộ $(x, y, z)$ nên không mất tính tổng quát, ta có thể giả sử $x = \max\{x, y, z\} \Rightarrow x \ge y, x \ge z$. Khi đó do $f$ đồng biến nên từ $(I)$ kéo theo

$$\begin{cases} f(y) = x \ge y = f(z) \\ f(y) = x \ge z = f(x) \end{cases} \Rightarrow \begin{cases} y \ge z \\ y \ge x. \end{cases}$$

Bằng cách lập luận như vậy ta cũng có $z \ge x, z \ge y$. Suy ra $x = y = z \ (*)$. Do đó

$$(I) \Leftrightarrow \begin{cases} x = y = z \\ x = f(x) \end{cases} \Leftrightarrow \begin{cases} x = y = z \\ x(x^2 - 7a^2) = 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} x = y = z = 0 \\ x = y = z = a\sqrt{7} \\ x = y = z = -a\sqrt{7}. \end{array}\right.$$

Vậy hệ $(I)$ có nghiệm $(x; y; z)$ là: $(0; 0; 0)$, $(a\sqrt{7}; a\sqrt{7}; a\sqrt{7})$, $(-a\sqrt{7}; -a\sqrt{7}; -a\sqrt{7})$. $\square$

*Nhận xét.* Một số bạn chỉ tìm được nghiệm $(0; 0; 0)$. Đẳng thức $(*)$ có thể được chứng minh bằng phương pháp phản chứng. Các bạn sau có lời giải đúng: **Nam Định:** *Vũ Thúy An*, 10 Toán 1, *Nguyễn Thanh Huyền*, 12 Toán 2, THPT chuyên Lê Hồng Phong, TP. Nam Định. **Bắc Giang:** *Chu Thị Ngân, Hoàng Mai Phương*, 11 Toán, THPT chuyên Bắc Giang. **Hưng Yên:** *Nguyễn Trung Hiếu, Nguyễn Thị Hoa, Đoàn Phú Thành, Trần Thị Phương Linh*, 10 Toán 1, THPT chuyên Hưng Yên. **Quảng Bình:** *Hoàng Kim Cá*, 10 Toán, THPT chuyên Võ Nguyên Giáp. **Quảng Nam:** *Đàm Thị Xuân Ý*, 11/1, THPT chuyên Nguyễn Bỉnh Khiêm. **Thừa Thiên Huế:** *Lê Cẩm Thanh Hà*, 12 Toán 2, *Nguyễn Đình Long, Bùi Nhật Minh, Nguyễn Thị Ngọc Mai, Nguyễn Ngọc Thanh*, 12 Toán 1, THPT chuyên Quốc học Huế. **Bến Tre:** *Lê Ngô Nhật Huy*, 11A1, THPT Lạc Long Quân, TP. Bến Tre. **Long An:** *Lê Trí Phú, Bùi Khánh Phong*, 12T1, *Phan Quý Lộc*, 11T1, THPT chuyên Long An. **Kon Tum:** *Nguyễn Ngọc Khánh Như*, 11T0, THPT chuyên Nguyễn Tất Thành, TP. Kon Tum. **Sóc Trăng:** *Lâm Quốc Bảo*, 12A7, THPT Hoàng Diệu, TP. Sóc Trăng.

*TRẦN HỮU NAM*

## Bài T7/483
*Giả sử $x = \dfrac{2013}{2015}$ là một nghiệm của đa thức $f(x) = a_0 + a_1 x + \dots + a_n x^n \in \mathbb{Z}[x]$. Hỏi tổng các hệ số của $f(x)$ có thể bằng $2017$ được không?*

**Lời giải.** *(Theo bạn Dương Đông Thư, 12 Toán 2, THPT Quốc học Huế, Thừa Thiên Huế).*

Ta chứng minh một kết quả tổng quát: Giả sử $x = \dfrac{p}{q}$, $(p, q) = 1$ là nghiệm của $f(x)$. Khi đó với mỗi số nguyên $m$ thì $p - mq$ là ước của $f(m)$.

Thật vậy, ta có biểu diễn $f(x)$ theo lũy thừa của $(x - m)$ như sau:

$$f(x) = b_0 + b_1(x - m) + b_2(x - m)^2 + \dots + b_n(x - m)^n = g(x - m) \qquad (1)$$

ở đó $g(x) = b_0 + b_1 x + \dots + b_n x^n \in \mathbb{Z}[x]$.

Từ $(1)$ suy ra

$$0 = f\left(\frac{p}{q}\right) = g\left(\frac{p}{q} - m\right) = g\left(\frac{p - mq}{q}\right).$$

Vậy $\dfrac{p - mq}{q}$ là nghiệm hữu tỷ của $g(x)$ với $(p - mq, q) = 1$ (do $(p, q) = 1$).

Do đó $p - mq$ là ước của $b_0 = f(m)$.

Đặc biệt với bài toán đã nêu $p = 2013$, $q = 2015$, $m = 1$ thì $-2$ là ước của $\displaystyle\sum_{i=0}^{n} a_i = 2017$.

Điều này là không thể. Do vậy tổng các hệ số của $f(x)$ không thể bằng $2017$. Nó phải là một số chẵn. $\square$

*Nhận xét.* Các bạn tham gia giải bài toán này đều có lời giải đúng. Xin được chúc mừng các bạn: **Vĩnh Long:** *Châu Minh Khánh*, 12T1, THPT chuyên Nguyễn Bỉnh Khiêm. **Quảng Bình:** *Hồ Anh*, 11 Toán, THPT chuyên Võ Nguyên Giáp. **Bắc Giang:** *Hoàng Mai Phương*, 11 Toán, THPT chuyên Bắc Giang. **Quảng Nam:** *Nguyễn Văn Khang*, 11/1, THPT chuyên Lê Thánh Tông. **Bến Tre:** *Lê Ngô Nhật Huy*, 11A1, THPT Lạc Long Quân. **Kon Tum:** *Nguyễn Ngọc Khánh Như*, 11 T0, THPT chuyên Nguyễn Tất Thành.

*ĐẶNG HÙNG THẮNG*

## Bài T8/483
*Cho ba đường tròn $(O_1, R_1)$; $(O_2, R_2)$ và $(O_3, R_3)$ đôi một tiếp xúc ngoài với nhau tại ba điểm $A, B, C$. Gọi $r$ là bán kính đường tròn nội tiếp tam giác $ABC$. Chứng minh rằng*

$$r \le \frac{R_1 + R_2 + R_3}{6\sqrt{3}}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-12-t8-483.svg' | relative_url }}" alt="Hình vẽ Bài T8/483">
</figure>

**Lời giải.** Gọi $O, I$ theo thứ tự là tâm đường tròn ngoại tiếp, tâm đường tròn nội tiếp $\triangle ABC$. Do $OB = OC$, $O_1 B = O_1 C$ nên $O_1 O$ là tia phân giác của $\widehat{O_3 O_1 O_2}$. Tương tự $O_2 O$ là tia phân giác của $\widehat{O_1 O_2 O_3}$. Từ đó $O$ là tâm đường tròn nội tiếp $\triangle O_1 O_2 O_3$. Sử dụng công thức Heron ta có:

$$S_{O_1 O_2 O_3}^2 = R_1 R_2 R_3(R_1 + R_2 + R_3),$$

mà $S_{O_1 O_2 O_3} = OA(R_1 + R_2 + R_3)$, suy ra

$$R^2 = OA^2 = \frac{R_1 R_2 R_3}{R_1 + R_2 + R_3}.$$

Theo BĐT Cauchy cho ba số dương $R_1, R_2, R_3$ ta thấy:

$$R^2 \le \frac{\left(\dfrac{R_1 + R_2 + R_3}{3}\right)^3}{R_1 + R_2 + R_3} = \frac{(R_1 + R_2 + R_3)^2}{27}.$$

Suy ra

$$R \le \frac{R_1 + R_2 + R_3}{3\sqrt{3}}. \qquad (1)$$

Mặt khác, từ hệ thức Euler: $OI^2 = R^2 - 2Rr$ dễ thấy $R \ge 2r \quad (2)$.

Từ $(1)$ và $(2)$ suy ra $r \le \dfrac{R_1 + R_2 + R_3}{6\sqrt{3}}$. Đẳng thức xảy ra khi và chỉ khi $R_1 = R_2 = R_3$. $\square$

*Nhận xét.* Số bài giải gửi về Toà soạn khá nhiều. Hầu hết theo hướng sử dụng công thức Heron, bất đẳng thức Cauchy và bất đẳng thức Euler $R \ge 2r$. Những bạn sau có lời giải gọn hơn cả: **Hà Nội:** *Nguyễn Minh Nghĩa*, 11A1, THPT Ứng Hòa A, Ứng Hòa. **Phú Thọ:** *Lê Na*, 10E, THPT Yên Lập, Yên Lập. **Hưng Yên:** *Nguyễn Trung Hiếu*, 10 Toán 1, THPT chuyên Hưng Yên. **Nam Định:** *Nguyễn Thanh Huyền*, 12 Toán 2, THPT chuyên Lê Hồng Phong. **Thanh Hóa:** *Đỗ Cao Bách Tùng*, 9B, THCS Trần Mai Ninh, TP. Thanh Hóa. **Thừa Thiên Huế:** *Nguyễn Trung Kiên*, 12 Toán 2, THPT chuyên Quốc học Huế. **Phú Yên:** *Phạm Minh Chiến*, 11T1, THPT chuyên Lương Văn Chánh, TP. Tuy Hòa. **Lâm Đồng:** *Nguyễn Tuấn Lộc, Phùng Trọng Nghĩa*, 10 Toán, *Võ Minh Quân*, 11 Toán, THPT chuyên Thăng Long, TP. Đà Lạt. **Đồng Tháp:** *Nguyễn Phúc Tăng, Nguyễn Nhật Hào, Huỳnh Tấn Phúc*, 10 Toán, THPT chuyên Nguyễn Quang Diêu. **Kon Tum:** *Nguyễn Ngọc Khánh Như*, 11T0, THPT chuyên Nguyễn Tất Thành. **Bến Tre:** *Lê Ngô Nhật Huy*, 11A1, THPT Lạc Long Quân. **Long An:** *Bùi Khánh Phong, Lê Trí Phú*, 12T1, THPT chuyên Long An. **TP. Hồ Chí Minh:** *Bùi Khánh Vĩnh*, 10CT1, THPT chuyên Lê Hồng Phong.

*HỒ QUANG VINH*

## Bài T9/483
*Cho các số thực dương $x, y, z$ thỏa mãn $x^2 + y^2 - 2z^2 + 2xy + yz + zx \le 0$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{x^4 + y^4}{z^4} + \frac{y^4 + z^4}{x^4} + \frac{z^4 + x^4}{y^4}.$$

**Lời giải.** Ta có

$$0 \ge x^2 + y^2 - 2z^2 + 2xy + yz + zx = (x + y)^2 + (x + y)z - 2z^2 = (x + y - z)(x + y + 2z) \Leftrightarrow z \ge x + y. \qquad (1)$$

Nhận xét: Với mọi các số thực dương $a, b$:
- $(a - b)^2 \ge 0 \Rightarrow (a + b)^2 \ge 4ab \Rightarrow \dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{4}{a + b}$.
- $(a - b)^2 \ge 0 \Rightarrow 2(a^2 + b^2) \ge (a + b)^2 \Rightarrow a^4 + b^4 \ge \dfrac{1}{2}(a^2 + b^2)^2 \ge \dfrac{1}{8}(a + b)^4$.

Áp dụng nhận xét trên ta có:

$$P = \frac{x^4 + y^4}{z^4} + \frac{y^4 + z^4}{x^4} + \frac{z^4 + x^4}{y^4} = \left(\frac{x^4}{y^4} + \frac{y^4}{x^4}\right) + \frac{x^4 + y^4}{z^4} + z^4\left(\frac{1}{x^4} + \frac{1}{y^4}\right)$$

$$\ge 2\sqrt{\frac{x^4}{y^4}\cdot\frac{y^4}{x^4}} + \frac{\dfrac{1}{8}(x + y)^4}{z^4} + z^4\cdot\frac{1}{8}\cdot\left(\frac{1}{x} + \frac{1}{y}\right)^4$$

$$\ge 2 + \frac{1}{8}\left(\frac{x + y}{z}\right)^4 + \frac{z^4}{8}\left(\frac{4}{x + y}\right)^4 = 2 + \frac{c}{8} + \frac{32}{c}$$

(với $c = \left(\dfrac{x + y}{z}\right)^4$, $0 < c \le 1$ theo $(1)$)

$$= 2 + \frac{1}{8}\left(c + \frac{1}{c}\right) + \frac{31\dfrac{7}{8}}{c} \ge 2 + \frac{1}{8}\cdot 2\sqrt{c\cdot\frac{1}{c}} + 31\frac{7}{8} = 2 + \frac{1}{4} + \frac{255}{8} = \frac{273}{8}.$$

Đẳng thức xảy ra khi và chỉ khi $x = y = \dfrac{z}{2}$.

Vậy giá trị nhỏ nhất là: $\min P = \dfrac{273}{8}$. $\square$

*Nhận xét.* Bài toán bất đẳng thức trên thuộc loại cơ bản, đơn giản. Hoan nghênh các bạn THCS sau tham gia và có lời giải đúng: **Bắc Ninh:** *Nguyễn Hữu Tuấn Nam*, 9A1, THCS Thị Trấn Chờ, Yên Phong. **Thanh Hóa:** *Thiều Đình Minh Hùng*, 9C, THCS Nhữ Bá Sỹ, Thị trấn Bút Sơn, Hoằng Hóa, *Phạm Anh Đức, Đỗ Cao Bách Tùng*, 9B, THCS Trần Mai Ninh, TP. Thanh Hóa.

*NGUYỄN MINH ĐỨC*

## Bài T10/483
*Tìm giá trị lớn nhất của biểu thức $T = \left(\dfrac{a + b}{c + d}\right)\left(\dfrac{a + c}{a + d} + \dfrac{b + d}{b + c}\right)$. Trong đó $a, b, c, d$ là các số thực thuộc đoạn $\left[\dfrac{1}{2}; \dfrac{2}{3}\right]$.*

**Lời giải.** Từ $a, b, c, d \ge \dfrac{1}{2}$ ta có:

$$\frac{a + b}{c + d}\cdot\frac{a + c}{a + d} = (a + b)\cdot\frac{a + c}{(c + d)(a + d)} \le a + b$$

(do $\dfrac{a + c}{(c + d)(a + d)} \le \dfrac{a + c}{\left(c + \dfrac{1}{2}\right)\left(a + \dfrac{1}{2}\right)} \le 1 \Leftrightarrow \left(a - \dfrac{1}{2}\right)\left(c - \dfrac{1}{2}\right) \ge 0$, bất đẳng thức này luôn đúng).

Tương tự $\left(\dfrac{a + b}{c + d}\right)\left(\dfrac{b + d}{b + c}\right) \le a + b$, do đó $T \le 2(a + b)$.

Do $a, b \le \dfrac{2}{3}$ cho nên $T \le 2(a + b) \le 2\cdot\dfrac{4}{3} = \dfrac{8}{3}$.

Đẳng thức xảy ra khi $c = d = \dfrac{1}{2}$; $a = b = \dfrac{2}{3}$.

Vậy giá trị lớn nhất của $T$ là $\dfrac{8}{3}$. $\square$

*Nhận xét.* Bài toán này không khó lắm nhưng có ít bạn gửi lời giải và phần nhiều đều dùng đạo hàm nên lời giải hơi dài và phức tạp. Các bạn sau đây (có một bạn không ghi tên và địa chỉ) có đáp số đúng: **Nghệ An:** *Trần Tiến Mạnh*, 11A1, THPT chuyên Đại học Vinh. **Long An:** *Lê Trí Phú*, 12T, *Phan Quý Lộc*, 11T1, THPT chuyên Long An; **Đăk Lăk:** *Lê Ngọc Đức*, 10 CT, THPT chuyên Nguyễn Du, TP. Buôn Ma Thuột; **Hưng Yên:** *Nguyễn Trung Hiếu*, 10 Toán 1, THPT chuyên Hưng Yên; **Thanh Hóa:** *Đỗ Cao Bách Tùng, Phạm Anh Đức*, 9B, THCS Trần Mai Ninh, TP. Thanh Hóa; **Đồng Tháp:** *Nguyễn Phúc Tăng*, 10 Toán, THPT chuyên Nguyễn Quang Diêu, TP. Cao Lãnh; **TP. Hồ Chí Minh:** *Bùi Khánh Vĩnh*, 10CT1, THPT chuyên Lê Hồng Phong; **Bắc Giang:** *Chu Thị Ngân*, 11 Toán, THPT chuyên Bắc Giang.

*VŨ ĐÌNH HÒA*

## Bài T11/483
*Cho $R(x)$ là một đa thức bậc $2017$. Chứng minh rằng tồn tại vô số các đa thức $P(x)$ thỏa mãn điều kiện*

$$P\left[\left(R^{2017}(t) + R(t) + 1\right)^2 - 2\right] = P^2\left(R^{2017}(t) + R(t) + 1\right) - 2. \qquad (1)$$

*Hãy tìm một hệ thức liên hệ giữa các đa thức $P(x)$ đó.*

**Lời giải.** Đặt $x = R^{2017}(t) + R(t) + 1$, khi đó $(1)$ trở thành

$$P(x^2 - 2) = \left(P(x)\right)^2 - 2. \qquad (2)$$

Để giải bài toán, trước hết ta cần bổ đề sau:

**Bổ đề.** Cho $a \ne 0, b, c$ là những số thực bất kỳ và $n \ge 1$ là số tự nhiên. Khi đó tồn tại nhiều nhất một đa thức $P(x)$ bậc $n$ thỏa mãn điều kiện

$$P(ax^2 + bx + c) = a\left(P(x)\right)^2 + bP(x) + c. \qquad (3)$$

*Chứng minh.* Giả sử $P(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1}x + a_n$, $a_0 \ne 0$ là đa thức thỏa mãn bài toán. Khi đó từ $(3)$ ta có

$$a_0(ax^2 + bx + c)^n + a_1(ax^2 + bx + c)^{n-1} + \dots + a_{n-1}(ax^2 + bx + c) + a_n$$

$$= a(a_0 x^n + a_1 x^{n-1} + \dots + a_n)^2 + b(a_0 x^n + a_1 x^{n-1} + \dots + a_n) + c.$$

Trong $(2)$ ta đem so sánh các hệ số của $x^{2n}, x^{2n-1}, \dots, x^n$ ta được

$$a_0 a^n = a_0^2 a; \qquad \varphi_1(a_0, a, b, c) = 2a a_0 a_1;$$

$$\varphi_2(a_0, a_1, a, b, c) = a a_1^2 + 2a a_0 a_2;$$

$$\varphi_3(a_0, a_1, a_2; a, b, c) = 2a_1 a_2 a + 2a_3 a_0 a; \dots$$

$$\varphi_n(a_0, a_1, \dots, a_{n-1}, a, b, c) = 2a_0 a_n a + 2a_0 a_n b,$$

trong đó $\varphi_1, \varphi_2, \dots, \varphi_n$ là các đa thức. Do $a_0 \ne 0$ và thêm $a \ne 0$ nên từ hệ trên ta suy ra các số $a_0, a_1, \dots, a_n$ là duy nhất. Vậy với mỗi số tự nhiên $n \ge 1$ luôn tồn tại duy nhất đa thức $P(x)$ với $\deg P(x) = n$ thỏa mãn bài toán trên.

*Bây giờ trở lại với bài toán.*

Trước hết theo bổ đề trên thì với mỗi số tự nhiên $n \ge 1$ tồn tại duy nhất một đa thức $P_n(x)$ bậc $n$ thỏa mãn $P_n(x^2 - 2) = P_n^2(x) - 2$. So sánh các hệ số của $x$ trong mỗi đa thức ta thu được:

$$P_1(x) = x; \quad P_2(x) = x^2 - 2; \quad P_3(x) = x^3 - 3x;$$

$$P_4(x) = x^4 - 4x^2 + 2; \quad P_5(x) = x^5 - 5x^3 + 5x.$$

Ta rút ra $P_3(x) = x P_2(x) - P_1(x)$; $P_4(x) = x P_3(x) - P_2(x)$; ... và dự đoán rằng

$$P_{n+2}(x) = x P_{n+1}(x) - P_n(x), \quad n \ge 1. \qquad (4)$$

Ta chứng minh nhận định $(4)$ bằng quy nạp theo $n$. Dễ thấy $n = 1, n = 2$ thì $(4)$ đúng.

Giả sử với $n$ nào đó thì các đa thức $P_n(x), P_{n+1}(x)$ thỏa mãn $(2)$. Ta chứng minh $P_{n+2}(x)$ thỏa mãn $(2)$. Thật vậy

$$\begin{aligned}
P_{n+2}(x^2 - 2) - P_{n+2}^2(x) + 2 &= (x^2 - 2)P_{n+1}(x^2 - 2) - P_n(x^2 - 2) - \left[x P_{n+1}(x) - P_n(x)\right]^2 + 2 \\
&= (x^2 - 2)\left[P_{n+1}^2(x) - 2\right] - \left[P_n^2(x) - 2\right] - x^2 P_{n+1}^2(x) + 2x P_{n+1}(x)P_n(x) - P_n^2(x) + 2 \\
&= -2P_{n+1}^2(x) - 2P_n^2(x) + 2x P_n(x)P_{n+1}(x) - 2x^2 + 8 \\
&= -2Q_n(x)
\end{aligned}$$

với $Q_n(x) = P_{n+1}^2(x) + P_n^2(x) - x P_n(x)P_{n+1}(x) + x^2 - 4$.

Nhưng lại có

$$\begin{aligned}
Q_n(x) &= \left[x P_n(x) - P_{n-1}(x)\right]^2 + P_n^2(x) - x\left[x P_n(x) - P_{n-1}(x)\right]P_n(x) + x^2 - 4 \\
&= P_n^2(x) + P_{n-1}^2(x) - x P_n(x)P_{n-1}(x) + x^2 - 4 = Q_{n-1}(x).
\end{aligned}$$

Bằng phương pháp lùi ta dẫn đến

$$Q_n(x) = Q_{n-1}(x) = \dots = Q_1(x) = (x^2 - 2)^2 + x^2 - x(x^2 - 2)x + x^2 - 4 = 0.$$

Từ đó suy ra $P_{n+2}(x^2 - 2) = \left[P_{n+2}(x)\right]^2 - 2$.

Vậy tất cả các đa thức $P_n(x)$ bậc $n$ được xác định bởi $P_1(x) = x$; $P_2(x) = x^2 - 2$; $P_n(x) = x P_{n-1}(x) - P_{n-2}(x)$, $n \ge 3$. $\square$

*Nhận xét.* Đây là bài toán về đồng nhất thức của dãy đa thức thuộc dạng khó. Ban biên tập nhận được hai bài giải đúng từ *Nguyễn Ngọc Khánh Như*, 11T0, THPT chuyên Nguyễn Tất Thành, **Kon Tum** và *Trần Thiện Thu Uyên*, 11/1, THPT chuyên Lê Thánh Tông, **Quảng Nam**.

*NGUYỄN VĂN MẬU*

## Bài T12/483
*Cho tam giác $ABC$. Đường tròn $(I)$ nội tiếp tam giác $ABC$, tiếp xúc với $AB, BC$ và $CA$ thứ tự tại $K, L$ và $M$. Đường thẳng $l$ đi qua $B$ khác với $AB$ và $BC$ cắt các đường thẳng $MK$ và $ML$ thứ tự tại $R$ và $S$. Chứng minh $\widehat{RIS}$ nhọn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-13-t12-483.svg' | relative_url }}" alt="Hình vẽ Bài T12/483">
</figure>

**Lời giải.** Ta cần có một bổ đề.

**Bổ đề.** Cho bốn điểm $A, B, C, D$ cùng thuộc $(O)$. $E = AB \cap CD$; $F = AC \cap BD$; $G = AD \cap BC$. $M$ là trung điểm của $EF$. Khi đó $\wp_{M/(O)} = \dfrac{1}{4}EF^2$.

Bổ đề trên rất quen thuộc, không trình bày cách chứng minh ở đây. Trở lại giải bài toán trên.

Gọi $O$ là trung điểm của $RS$; $P$ là giao điểm của $KS$ và $LR$, $r$ là bán kính của $(I)$. Chú ý $R = KM \cap PL$; $B = KK \cap LL$ và $R, S, B$ thẳng hàng, áp dụng định lí Pascal cho sáu điểm $\begin{pmatrix} K & P & L \\ L & M & K \end{pmatrix}$, suy ra $P$ thuộc $(I)$. Do đó, theo bổ đề trên,

$$OI^2 - r^2 = \wp_{O/(I)} = \frac{1}{4}RS^2 = OR^2 = OS^2.$$

Vậy $OI > OR = OS$. Do đó $\widehat{RIS}$ nhọn. $\square$

*Nhận xét.*
1) Bài toán này là mở rộng bài toán 5, IMO 1998.
2) Chỉ có hai bạn tham gia giải và lời giải cũng chưa hoàn chỉnh: **Lâm Đồng:** *Võ Minh Quân*, 11 Toán, THPT chuyên Thăng Long, Đà Lạt; **Long An:** *Phan Quý Lộc*, 11T1, THPT chuyên Long An.

*NGUYỄN MINH HÀ*

## Bài L1/483
*Trên mặt chất lỏng có hai nguồn sóng kết hợp dao động đồng pha, phát đồng thời sóng có bước sóng bằng $1{,}2\,\text{cm}$. Hai điểm $C$ và $D$ thuộc cùng một elip trên mặt chất lỏng nhận $A, B$ là hai tiêu điểm. Biết hiệu số khoảng cách từ hai nguồn tới $C$ và $D$ lần lượt là $AC - BC = 4{,}8\,\text{cm}$ và $AD - BD = 0{,}4\,\text{cm}$. Coi biên độ sóng do mỗi nguồn gửi đến mỗi điểm trên elip nói trên đều bằng nhau. Tại thời điểm $t$ nào đó, li độ của điểm $C$ là $1{,}5\,\text{mm}$ thì li độ của điểm $D$ là bao nhiêu?*

**Lời giải.** Phương trình sóng tổng hợp tại điểm cách $2$ nguồn những khoảng $d_1$ và $d_2$:

$$u = 2a\cos\left(\frac{\pi(d_2 - d_1)}{\lambda}\right)\cos\left(\omega t - \frac{\pi(d_1 + d_2)}{\lambda}\right).$$

Hai điểm trên cùng một elip nên $(d_1 + d_2)$ bằng hằng số nên:

$$\frac{u_C}{u_D} = \frac{\cos\left(\dfrac{\pi\cdot\Delta d_C}{\lambda}\right)}{\cos\left(\dfrac{\pi\cdot\Delta d_D}{\lambda}\right)} = \frac{\cos\left(\dfrac{\pi\cdot 4{,}8}{1{,}2}\right)}{\cos\left(\dfrac{\pi\cdot 0{,}4}{1{,}2}\right)} = 2.$$

Do đó khi li độ dao động của điểm $C$ bằng $1{,}5\,\text{mm}$ thì li độ của điểm $D$ sẽ bằng $0{,}75\,\text{mm}$. $\square$

*Nhận xét.* Các bạn sau có lời giải đúng: **Hưng Yên:** *Nguyễn Thị Diễm Ly*, 12A1, THPT Dương Quảng Hàm; **Thừa Thiên Huế:** *Ngô Nguyễn Quỳnh Thơ*, 12 Toán 2, THPT chuyên Quốc học Huế.

*NGUYỄN XUÂN QUANG*

## Bài L2/483
*Đặt điện áp $u = U\sqrt{2}\cos\omega t$ (V) (trong đó $U$ không đổi, $\omega$ có thể thay đổi được) vào hai đầu một đoạn mạch $AB$ gồm điện trở thuần $R$, cuộn cảm thuần có độ tự cảm $L$ và tụ điện có điện dung $C$ mắc nối tiếp. Cho biết $L = CR^2$. Thay đổi tần số góc của điện áp người ta tìm được hai giá trị là $\omega_1 = 50\pi\,(\text{rad/s})$ và $\omega_2 = 80\pi\,(\text{rad/s})$ ứng với hệ số công suất của đoạn mạch có giá trị bằng nhau. Với hai giá trị bằng nhau đó hãy xác định hệ số công suất của đoạn mạch.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-14-l2-483.svg' | relative_url }}" alt="Giản đồ vectơ Bài L2/483">
</figure>

**Lời giải.** Từ giả thiết ta có: với mọi $\omega$ thì $Z_L = \dfrac{R^2}{Z_C} \Rightarrow U_{RL} \perp U_{RC}$. Theo đề bài ta có giản đồ vectơ như hình trên. Từ giản đồ ta có hệ số công suất trong hai trường hợp bằng nhau nên

$$U_R = U\cos\varphi = \text{hằng số}.$$

$$\begin{cases} \tan\varphi_1 = \dfrac{Z_{C_1} - Z_{L_1}}{R} \\[8pt] \tan\varphi_2 = \dfrac{Z_{L_2} - Z_{C_2}}{R} \end{cases} \Rightarrow Z_{L_1} + Z_{L_2} = Z_{C_1} + Z_{C_2}$$

$$\Rightarrow Z_{L_1} + \frac{8}{5}Z_{L_1} = Z_{C_1} + \frac{5}{8}Z_{C_1} \Rightarrow Z_{L_1} = \frac{5}{8}Z_{C_1}$$

$$\Rightarrow R^2 = Z_{L_1}Z_{C_1} = \frac{5}{8}Z_{C_1}^2 \Rightarrow R = \sqrt{\frac{5}{8}}Z_{C_1}$$

$$\Rightarrow \tan\varphi_1 = \frac{Z_{C_1} - \dfrac{5}{8}Z_{C_1}}{\sqrt{\dfrac{5}{8}}Z_{C_1}} = \frac{3}{\sqrt{40}} \Rightarrow \cos\varphi_1 = \frac{2\sqrt{10}}{7}.$$

*Nhận xét.* Chúc mừng một bạn duy nhất đã có lời giải đúng đề ra kì này (Bạn quên ghi tên và địa chỉ).

*ĐINH THỊ THÁI QUỲNH*
