---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/237 – T10/237 và L1/237 – L2/237)"
slug: "02-giai-bai-ky-truoc-237"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 241
month: "07"
year: 1997
magazine_pages: "2–8"
pages: "2–8"
lang: vi
permalink: /thtt/241/02-giai-bai-ky-truoc-237/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 241">
</figure>

## Bài T1/237

**Đề bài.** Cho số $A$ có 1997 chữ số trong đó có 1996 chữ số $5$ và một chữ số khác $5$. Hỏi $A$ có thể là số chính phương hay không, tại sao?

**Lời giải.** Gọi $a$ là chữ số khác $5$ của $A$, ta có tổng các chữ số của $A$ là $1996 \cdot 5 + a = 9980 + a$, suy ra số dư trong phép chia của $A$ cho $9$ là $8 + a \pmod{9}$ $(*)$. Nếu $A$ chính phương thì $A$ bằng $k^2$, mà số dư trong phép chia của $k$ cho $9$ là $0, \pm 1, \pm 2, \pm 3, \pm 4$ nên số dư trong phép chia của $A$ cho $9$ là $0, 1, 4, 7$. Như vậy, từ $(*)$ ta có các giá trị mà $a$ có thể nhận là: $1, 2, 5$ (loại $5$ theo giả thiết). Xét các trường hợp:

1. $A$ có chữ số tận cùng là $a$. Do $A$ chính phương nên $a$ không thể bằng $2$ và $8$ mà bằng $1$, và $A$ có dạng $(10m + 1)^2 = 100m^2 + 20m + 1$, suy ra chữ số hàng chục của $A$ là số chẵn, khác $5$, nên trường hợp này không xảy ra.
2. $A$ có chữ số tận cùng khác $a$, tức là $5$. Suy ra $A$ có dạng $(10m + 5)^2 = 100m(m + 1) + 25$. Từ đó ta có $a = 2$ và chữ số hàng trăm của $A$ là số chẵn (vì $m(m + 1)$ chẵn), tức là khác $5$, mâu thuẫn với giả thiết.

Vậy không thể xảy ra trường hợp $A$ chính phương.

**Nhận xét.** Có 196 bài giải, trong đó có 5 bài giải sai. Tiêu biểu có lời giải tốt gồm các bạn: Nguyễn Cao Thuyên, Nguyễn Nhật Anh, Mai Hàn Giang (Quảng Ngãi), Trần Đình Khiêm (Thừa Thiên – Huế), Phạm Lâm Quý (Quảng Ninh), Lê Quang Đạo (Nghệ An), Trương Minh Trọn, Tống Thành Vũ (Thanh Hóa), Tô Minh Hoàng (Hải Dương), Nguyễn Hoài Thanh (Vĩnh Phú), Trần Tuấn Anh (Khánh Hòa), Nguyễn Trọng Kiên (Nam Định), Ngô Quốc Anh (Đắk Lắk), Dương Mạnh Toàn (Ninh Bình), Lương Thế Nhân (Bạc Liêu), Thái Văn Việt (Hải Phòng), Nguyễn Mạnh Thắng (Hà Tây)...

*ĐẶNG VIỄN*

---

## Bài T2/237

**Đề bài.** Giải phương trình:
$$19 + 10x^4 - 14x^2 = (5x^2 - 38)\sqrt{x^2 - 2}.$$

**Lời giải** *(của Tô Minh Hoàng, 8T, NK Hải Dương và Trần Huy Đức, 8T, NC Can Lộc, Hà Tĩnh)*.

Điều kiện có nghĩa của phương trình: $x \in \mathbb{R}$, $|x| \ge \sqrt{2}$.

Đặt $t = \sqrt{x^2 - 2}$ ($t \in \mathbb{R}, t \ge 0$). Khi đó phương trình đã cho trở thành:
$$19 + 10(t^4 + 4t^2 + 4) - 14(t^2 + 2) = [5(t^2 + 2) - 38]t$$
hay $10t^4 - 5t^3 + 26t^2 + 28t + 31 = 0 \Leftrightarrow$
$$10t^2\left(t - \frac{1}{4}\right)^2 + \frac{203}{8}t^2 + 28t + 31 = 0. \qquad (1)$$

Ta thấy vế trái của $(1)$ lớn hơn $0$ với mọi $t \ge 0$. Từ đó suy ra phương trình đã cho vô nghiệm.

**Nhận xét.** Nhiều bạn có lời giải tốt như: Chu Mạnh Dũng (Bắc Giang), Nguyễn Đức Hải, Nguyễn Trung Lập, Nguyễn Thanh Tú (Vĩnh Phúc), Lưu Tiến Đức, Hoàng Minh Hoàng (Hà Tây), Phùng Quang Trung (Nam Định), Hà Xuân Giáp, Hà Thị Phương Thảo, Trịnh Lê Hùng (Thanh Hóa), Phan Việt Bắc, Nguyễn Đình Quân (Nghệ An), Dương Chí Vịnh (Hà Tĩnh), Đặng Thị Tố Như (Quảng Bình), Nguyễn Nhật Anh, Huỳnh Minh Sơn (Quảng Ngãi), Trần Thế Minh (Bạc Liêu)...

*TỐ NGUYÊN*

---

## Bài T3/237

**Đề bài.** Cho $n$ số dương $x_1, x_2, \dots, x_n$ ($n \in \mathbb{N}; n \ge 3$). Chứng minh:
$$\frac{x_1}{x_n + x_2} + \frac{x_2}{x_1 + x_3} + \frac{x_3}{x_2 + x_4} + \dots + \frac{x_{n-1}}{x_{n-2} + x_n} + \frac{x_n}{x_{n-1} + x_1} \ge \frac{n}{2}\left[2\sqrt[n]{\frac{(x_1 + x_2)(x_2 + x_3)\cdots(x_n + x_1)}{(x_n + x_2)(x_1 + x_3)\cdots(x_{n-1} + x_1)}} - 1\right].$$

**Lời giải.** Đặt:
$$M = \frac{x_1}{x_n + x_2} + \frac{x_2}{x_1 + x_3} + \dots + \frac{x_{n-1}}{x_{n-2} + x_n} + \frac{x_n}{x_{n-1} + x_1}$$
$$P = \frac{x_n}{x_n + x_2} + \frac{x_1}{x_1 + x_3} + \dots + \frac{x_{n-2}}{x_{n-2} + x_n} + \frac{x_{n-1}}{x_{n-1} + x_1}$$
$$Q = \frac{x_2}{x_n + x_2} + \frac{x_3}{x_1 + x_3} + \dots + \frac{x_n}{x_{n-2} + x_n} + \frac{x_1}{x_{n-1} + x_1}.$$

Áp dụng bất đẳng thức Côsi cho $n$ số dương ta có:
$$M + P = \frac{x_1 + x_n}{x_n + x_2} + \frac{x_2 + x_1}{x_1 + x_3} + \dots + \frac{x_n + x_{n-1}}{x_{n-1} + x_1} \ge n\sqrt[n]{\frac{(x_1 + x_n)(x_2 + x_1)\cdots(x_n + x_{n-1})}{(x_n + x_2)(x_1 + x_3)\cdots(x_{n-1} + x_1)}}$$
$$M + Q = \frac{x_1 + x_2}{x_n + x_2} + \frac{x_2 + x_3}{x_1 + x_3} + \dots + \frac{x_n + x_1}{x_{n-1} + x_1} \ge n\sqrt[n]{\frac{(x_1 + x_2)(x_2 + x_3)\cdots(x_n + x_1)}{(x_n + x_2)(x_1 + x_3)\cdots(x_{n-1} + x_1)}}.$$
*(Chú thích: bản in gốc in nhầm dòng thứ hai là $M + P$ thay vì $M + Q$.)*

Cộng từng vế của hai bất đẳng thức và lưu ý $P + Q = n$, ta được:
$$2M + P + Q \ge 2n\sqrt[n]{\frac{(x_1 + x_2)(x_2 + x_3)\cdots(x_n + x_1)}{(x_n + x_2)(x_1 + x_3)\cdots(x_{n-1} + x_1)}}.$$

Suy ra:
$$M \ge \frac{n}{2}\left[2\sqrt[n]{\frac{(x_1 + x_2)(x_2 + x_3)\cdots(x_n + x_1)}{(x_n + x_2)(x_1 + x_3)\cdots(x_{n-1} + x_1)}} - 1\right].$$

Đẳng thức xảy ra khi và chỉ khi $x_1 = x_2 = \dots = x_n$.

**Nhận xét.**
1. Hầu hết các bạn đều chứng minh đúng. Nhiều bạn xét:
$$A = \left(\frac{x_1}{x_n + x_2} + \frac{1}{2}\right) + \left(\frac{x_2}{x_1 + x_3} + \frac{1}{2}\right) + \dots + \left(\frac{x_n}{x_{n-1} + x_1} + \frac{1}{2}\right)$$
$$= \frac{(x_1 + x_2) + (x_1 + x_n)}{2(x_2 + x_n)} + \frac{(x_2 + x_3) + (x_1 + x_2)}{2(x_1 + x_3)} + \dots + \frac{(x_{n-1} + x_n) + (x_n + x_1)}{2(x_{n-1} + x_1)}.$$
Áp dụng bất đẳng thức Côsi cho các cặp số dương ta có:
$$A \ge \frac{\sqrt{(x_1 + x_2)(x_1 + x_n)}}{x_2 + x_n} + \frac{\sqrt{(x_2 + x_3)(x_1 + x_2)}}{x_1 + x_3} + \dots + \frac{\sqrt{(x_{n-1} + x_n)(x_n + x_1)}}{x_{n-1} + x_1} = B.$$
Cuối cùng, áp dụng bất đẳng thức Côsi cho $n$ số dương sẽ có:
$$B \ge n\sqrt[n]{\frac{(x_1 + x_2)(x_2 + x_3)\cdots(x_n + x_1)}{(x_2 + x_n)(x_1 + x_3)\cdots(x_{n-1} + x_1)}}.$$
Do $A = M + \dfrac{n}{2}$ nên từ đó suy ra điều phải chứng minh.
2. Các bạn có lời giải tốt hơn tiêu biểu: Đỗ Hồng Quân (Phú Thọ), Nguyễn Phong Thiên, Lương Việt Cường (Hải Phòng), Đặng Hoài Thu, Hoàng Thùy Giang (Thái Bình), Hoàng Minh Phúc (Nghệ An), Nguyễn Thị Nga (Hà Tây), Lương Thế Nhân (Bạc Liêu), Nguyễn Quang Thi (Đà Nẵng), Lư Bơn Vinh (TP Hồ Chí Minh), Nguyễn Trọng Kiên (Nam Định), Nguyễn Hoàng Quân (Vĩnh Long), Hoàng Thanh Lâm (An Giang), Trần Tuấn Anh (Khánh Hòa), Lê Chí Hùng (Thanh Hóa), Nguyễn Thị Minh Thoa (Hà Nội), Huỳnh Công Phước (Thừa Thiên – Huế)... Bạn nhỏ tuổi nhất có lời giải tốt là Nguyễn Thu Trang, 6A, Chuyên Vĩnh Tường (Vĩnh Phú).

*LÊ THỐNG NHẤT*

---

## Bài T4/237

**Đề bài.** Giả sử $AA', BB', CC'$ là các đường phân giác trong của $\triangle ABC$. Gọi $L$ là giao điểm của $AA'$ và $B'C'$, $K$ là giao điểm của $CC'$ và $A'B'$. Chứng minh rằng $BB'$ là phân giác của góc $KBL$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-04-bai-t4-237.svg' | relative_url }}" alt="Tam giác ABC với các phân giác AA', BB', CC' và các giao điểm L, K">
  <figcaption>Hình vẽ bài T4/237</figcaption>
</figure>

**Lời giải.** Kẻ $KK_1 \parallel LL_1 \parallel BB'$ ($K_1 \in BC$, $L_1 \in AB$). Theo định lí Talet ta có:
$$\frac{BK_1}{BA'} = \frac{B'K}{B'A'} \quad \text{và} \quad \frac{K_1K}{BB'} = \frac{A'K}{A'B'}.$$

Suy ra:
$$\frac{BK_1}{KK_1} = \frac{B'K}{A'K} \cdot \frac{BA'}{BB'}. \qquad (1)$$

Mặt khác, theo tính chất đường phân giác $CK$ trong $\triangle CA'B'$:
$$\frac{B'K}{A'K} = \frac{CB'}{CA'}. \qquad (2)$$

Từ $(1)$ và $(2)$ ta có:
$$\frac{BK_1}{KK_1} = \frac{CB'}{CA'} \cdot \frac{BA'}{BB'}. \qquad (3)$$

Xét $\triangle ABC$ với $AA', BB'$ là phân giác ta có:
$$\frac{BA'}{CA'} = \frac{AB}{AC} = \frac{c}{b}; \qquad CB' = \frac{ab}{a + c}. \qquad (4)$$

Từ $(3)$ và $(4)$ suy ra:
$$\frac{BK_1}{KK_1} = \frac{ac}{a + c} \cdot \frac{1}{BB'}.$$

Tương tự:
$$\frac{BL_1}{LL_1} = \frac{ac}{a + c} \cdot \frac{1}{BB'}.$$

Nên:
$$\frac{BK_1}{KK_1} = \frac{BL_1}{LL_1}. \qquad (5)$$

Ta lại có:
$$\widehat{BK_1K} = 180^\circ - \widehat{KK_1C} = 180^\circ - \frac{\widehat{B}}{2},$$
$$\widehat{BL_1L} = 180^\circ - \widehat{LL_1A} = 180^\circ - \frac{\widehat{B}}{2}.$$

Suy ra $\widehat{BK_1K} = \widehat{BL_1L}$ $(6)$.

Từ $(5)$ và $(6)$ ta có $\triangle BK_1K \sim \triangle BL_1L$. Suy ra $\widehat{LBL_1} = \widehat{KBK_1}$. Vậy $BB'$ là phân giác góc $KBL$.

**Nhận xét.** Tiêu biểu có các bạn giải tốt: Đỗ Quang Khánh (Quảng Ninh), Nguyễn Phong Thiên, Vũ Anh Dũng (Hải Phòng), Nguyễn Trung Lập, Vũ Văn Phong (Vĩnh Phúc), Đỗ Thị Thu Hà (Hòa Bình), Phạm Viết Khoa (Bắc Ninh), Đỗ Thanh Hiền (Hà Tây), Vũ Đình Hoàng, Đỗ Quang Anh (Hà Nội), Nguyễn Công Tuấn, Trần Đức Hậu (Nam Định), Trịnh Lê Hùng, Trương Minh Tuấn (Thanh Hóa), Hà Văn Đạt, Hoàng Minh Phúc (Nghệ An), Nguyễn Viết Cường (Hà Tĩnh), Huỳnh Công Phước (Thừa Thiên – Huế), Trần Tuấn Anh (Khánh Hòa), Nguyễn Tiến Hùng (Bình Dương), Võ Hữu Danh (Đồng Nai), Bùi Chính Quang (Bà Rịa – Vũng Tàu), Trần Anh Khoa (Bạc Liêu)...

*VŨ KIM THỦY*

---

## Bài T5/237

**Đề bài.** Cho tam giác $ABC$ có góc $B$ bằng $30^\circ$. Dựng phía ngoài tam giác đều $ACD$. Chứng minh rằng: $BD^2 = AB^2 + BC^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-05-bai-t5-237.svg' | relative_url }}" alt="Tam giác ABC có góc B bằng 30 độ, tam giác đều ACD và tam giác đều BCE">
  <figcaption>Hình vẽ bài T5/237</figcaption>
</figure>

**Lời giải.** Trên nửa mặt phẳng bờ $BC$ không chứa điểm $A$ dựng tam giác đều $BCE$. Xét phép quay tâm $C$ góc quay $60^\circ$ ngược chiều kim đồng hồ (hình vẽ) biến: $E \to B$, $A \to D$, do đó $EA \to BD$, suy ra $BD = AE$.

Mặt khác, $\widehat{ABE} = \widehat{ABC} + \widehat{CBE} = 30^\circ + 60^\circ = 90^\circ$ nên $\triangle ABE$ vuông đỉnh $B$ và ta có:
$$BD^2 = AE^2 = AB^2 + BE^2 = AB^2 + BC^2.$$

**Nhận xét.** Có 347 bài giải, tất cả đều giải đúng. Các bạn giải theo phương pháp quay trình bày thiếu chặt chẽ hoặc giải chặt chẽ nhưng dài dòng. Các bạn giải bằng cách chứng minh tam giác bằng nhau thì thiếu các trường hợp góc $ABC$ lớn hơn hoặc bằng $120^\circ$. Tiêu biểu có lời giải tốt gồm các bạn: Nguyễn Ngọc Giang, Nguyễn Đức Tiến, Lê Cường (Hà Nội), Phạm Đức Hiệp, Vũ Thùy Linh, Nguyễn Phong Thiên (Hải Phòng), Trần Anh Khoa, Trần Thế Minh (Bạc Liêu), Đặng Trung Thành (Đắk Lắk), Phạm Viết Khoa (Bắc Ninh), Nguyễn Thị Thanh Thiện (TP Hồ Chí Minh), Nguyễn Trọng Kiên (Nam Định), Lại Thế Tài (Thanh Hóa), Nguyễn Xuân Giao, Hà Văn Đạt (Nghệ An), Đặng Thị Tố Như (Quảng Bình), Đinh Hữu Toàn (Ninh Bình), Phạm Tuấn Anh (Quảng Ngãi), Nguyễn Quang Anh Tuấn (Đà Nẵng), Nguyễn Thị Ngọc Lan (Vĩnh Long)...

*ĐẶNG VIỄN*

---

## Bài T6/237

**Đề bài.** Cho dãy số $a_1, a_2, a_3, \dots$ thỏa mãn: $a_1 = 1$, $a_2 = 3$, $a_{n+1} = (n + 2)a_n - (n + 1)a_{n-1}$ $\forall n \ge 2$. Tìm tất cả các giá trị của $n$ để $a_n$ là số chính phương.

**Lời giải** *(của Đỗ Quang Dương, 10T THPT Hoàng Văn Thụ – Hòa Bình)*.

1. Để giải bài đã ra ta sẽ giải **Bài toán khái quát**: Cho số nguyên $p \ge 2$. Cho dãy số $a_1, a_2, a_3, \dots$ thỏa mãn $a_1 = 1$, $a_2 = 3$, $a_{n+1} = (n + 2)a_n - (n + 1)a_{n-1}$ $\forall n \ge 2$. Hãy tìm tất cả các giá trị của $n$ để $a_n$ là lũy thừa bậc $p$ của một số tự nhiên.

Với mỗi $n \ge 2$, đặt $b_n = a_n - a_{n-1}$. Khi đó, từ công thức xác định dãy $\{a_n\}$, ta sẽ có: $b_n = n \cdot b_{n-1}$ $\forall n \ge 3$. Suy ra $b_n = n!$ $\forall n \ge 3$. Kết hợp với $b_2 = a_2 - a_1 = 3 - 1 = 2!$ ta được $b_n = n!$ $\forall n \ge 2$. Do đó, với mỗi $n \ge 2$ ta có:
$$a_n = \sum_{k=2}^{n} (a_k - a_{k-1}) + a_1 = \sum_{k=2}^{n} b_k + 1 = \sum_{k=1}^{n} k!.$$

Kết hợp với $a_1 = 1 = 1!$ ta được:
$$a_n = \sum_{k=1}^{n} k! \quad \forall n \ge 1. \qquad (1)$$

- **Xét $p = 2$.** Khi đó, do từ $(1)$ ta có $a_n \equiv 3 \pmod{10}$ $\forall n \ge 5$ nên suy ra $a_n \ne a^2$ $\forall a \in \mathbb{N}$, $\forall n \ge 5$ (vì các số chính phương chỉ có thể tận cùng bởi $0, 1, 4, 5, 6, 9$). Với $n = 1, 2, 3, 4$, bằng cách thử trực tiếp, ta thấy $a_n$ là số chính phương khi và chỉ khi $n = 1, n = 3$.
- **Xét $p > 2$.** Khi đó, do $a_n \equiv 0 \pmod{3}$ $\forall n \ge 2$ (suy ra từ $(1)$) nên điều kiện cần để $\exists a \in \mathbb{N}$ sao cho $a_n = a^p$ là $a_n \equiv 0 \pmod{27}$ hoặc $a_n = 1$. Từ $(1)$ ta có $a_n > 1$ $\forall n \ge 2$, và
$$a_n = a_8 + \sum_{k=9}^{n} k! \quad \forall n \ge 9.$$
Suy ra $a_n \equiv a_8 \pmod{27}$ $\forall n \ge 9$. Mà $a_8 = 46233 \equiv 1 \pmod{27}$ nên $a_n \equiv 1 \pmod{27}$ $\forall n \ge 8$. Như vậy, $\forall n \ge 8$ đều không tồn tại $a \in \mathbb{N}$ sao cho $a_n = a^p$. Với $1 \le n \le 7$, bằng cách thử trực tiếp ta thấy chỉ có duy nhất giá trị $n = 1$ là giá trị cần tìm.

2. Bài đã ra là trường hợp đặc biệt của Bài toán khái quát, khi $p = 2$. Theo đó, tất cả các giá trị $n$ thỏa mãn yêu cầu của bài toán đã ra là: $n = 1$ và $n = 3$.

**Nhận xét.** Tòa soạn nhận được lời giải của 195 bạn. Trong số đó có: 97 bạn cho lời giải tốt; 87 bạn cho lời giải không hoàn chỉnh do để sót giá trị $n = 1$; 11 bạn cho lời giải sai do đã xét sai số hạng tổng quát của dãy $\{a_n\}$.

*NGUYỄN KHẮC MINH*

---

## Bài T7/237

**Đề bài.** Chứng minh rằng $\forall a_1, a_2, \dots, a_n > 0$ và $\forall x_1, x_2, \dots, x_n \in \mathbb{R}$ ta có bất đẳng thức sau:
$$\frac{1}{n - 1}(x_1 + x_2 + \dots + x_n)^2 \le \left(\frac{a_1^{m+1}}{S - a_1} + \dots + \frac{a_n^{m+1}}{S - a_n}\right)\left(\frac{x_1^2}{a_1^m} + \frac{x_2^2}{a_2^m} + \dots + \frac{x_n^2}{a_n^m}\right)$$
$\forall m, n \in \mathbb{N};\; m, n \ge 2$ và $S = a_1 + a_2 + \dots + a_n$.

**Lời giải** *(của nhiều bạn)*. Không mất tổng quát, giả sử $a_1 \ge a_2 \ge \dots \ge a_n$. Khi đó, do $a_i > 0$ $\forall i = 1, \dots, n$ và $m \in \mathbb{N}$, ta có:
$$a_1^m \ge a_2^m \ge \dots \ge a_n^m \qquad (1)$$
và:
$$\frac{a_1}{S - a_1} \ge \frac{a_2}{S - a_2} \ge \dots \ge \frac{a_n}{S - a_n}. \qquad (2)$$

Áp dụng bất đẳng thức Trêbưsep cho hai dãy không tăng $(1)$ và $(2)$, ta được:
$$(a_1^m + a_2^m + \dots + a_n^m)\left(\frac{a_1}{S - a_1} + \dots + \frac{a_n}{S - a_n}\right) \le n\left(\frac{a_1^{m+1}}{S - a_1} + \dots + \frac{a_n^{m+1}}{S - a_n}\right). \qquad (3)$$

Mà:
$$\frac{a_1}{S - a_1} + \dots + \frac{a_n}{S - a_n} = \left(\frac{S}{S - a_1} - 1\right) + \dots + \left(\frac{S}{S - a_n} - 1\right) = S\left(\frac{1}{S - a_1} + \dots + \frac{1}{S - a_n}\right) - n$$
$$= \frac{1}{n - 1}[(S - a_1) + \dots + (S - a_n)]\left(\frac{1}{S - a_1} + \dots + \frac{1}{S - a_n}\right) - n \ge \frac{n^2}{n - 1} - n = \frac{n}{n - 1}.$$

Nên từ $(3)$ ta có:
$$\frac{1}{n - 1}(a_1^m + a_2^m + \dots + a_n^m) \le \frac{a_1^{m+1}}{S - a_1} + \frac{a_2^{m+1}}{S - a_2} + \dots + \frac{a_n^{m+1}}{S - a_n}. \qquad (4)$$

Áp dụng bất đẳng thức Bunhiacopxki cho hai bộ số $\left(\dfrac{x_1}{\sqrt{a_1^m}}, \dfrac{x_2}{\sqrt{a_2^m}}, \dots, \dfrac{x_n}{\sqrt{a_n^m}}\right)$ và $\left(\sqrt{a_1^m}, \sqrt{a_2^m}, \dots, \sqrt{a_n^m}\right)$ ta được:
$$\left(\frac{x_1^2}{a_1^m} + \frac{x_2^2}{a_2^m} + \dots + \frac{x_n^2}{a_n^m}\right)(a_1^m + a_2^m + \dots + a_n^m) \ge (x_1 + x_2 + \dots + x_n)^2.$$

Suy ra:
$$\frac{(x_1 + x_2 + \dots + x_n)^2}{a_1^m + a_2^m + \dots + a_n^m} \le \frac{x_1^2}{a_1^m} + \frac{x_2^2}{a_2^m} + \dots + \frac{x_n^2}{a_n^m}. \qquad (5)$$

Do các vế của $(4)$ và $(5)$ đều là các số dương nên nhân vế theo vế hai bất đẳng thức cùng chiều $(4)$ và $(5)$ ta được:
$$\frac{1}{n - 1}(x_1 + x_2 + \dots + x_n)^2 \le \left(\frac{a_1^{m+1}}{S - a_1} + \dots + \frac{a_n^{m+1}}{S - a_n}\right)\left(\frac{x_1^2}{a_1^m} + \frac{x_2^2}{a_2^m} + \dots + \frac{x_n^2}{a_n^m}\right).$$

Dấu "$=$" ở bất đẳng thức trên xảy ra $\Leftrightarrow$ dấu "$=$" xảy ra đồng thời ở $(4)$ và $(5)$ $\Leftrightarrow \begin{cases} a_1 = a_2 = \dots = a_n \\ x_1 = x_2 = \dots = x_n. \end{cases}$

**Nhận xét.**
1. Tòa soạn nhận được lời giải của 240 bạn. Tất cả các bạn đều cho lời giải đúng. Không ít bạn quên không xét điều kiện xảy ra dấu "$=$" ở bất đẳng thức cần chứng minh.
2. Một số bạn có nhận xét đúng rằng điều kiện "$m \in \mathbb{N}, m \ge 2$" đã cho trong đề bài là quá mạnh; điều kiện đó có thể được thay thế bởi $m > 0$.
3. Một số bạn đã nêu ra và giải quyết đúng một số bài toán khái quát từ bài đã ra.

*NGUYỄN KHẮC MINH*

---

## Bài T8/237

**Đề bài.** Tìm phần nguyên của số $S$ xác định bởi:
$$S = \operatorname{tg}^4 \frac{3\pi}{7} + \operatorname{tg}^4 \frac{2\pi}{7} + 2\left(\operatorname{tg}^2 \frac{3\pi}{7} + \operatorname{tg}^2 \frac{2\pi}{7}\right).$$

**Giải** *(của đa số các bạn)*. Sử dụng công thức $1 + \operatorname{tg}^2 \alpha = \dfrac{1}{\cos^2 \alpha}$, ta được:
$$S + 2 = \left(1 + \operatorname{tg}^2 \frac{3\pi}{7}\right)^2 + \left(1 + \operatorname{tg}^2 \frac{2\pi}{7}\right)^2 = \frac{1}{\cos^4 \frac{3\pi}{7}} + \frac{1}{\cos^4 \frac{2\pi}{7}}.$$

Suy ra:
$$S + 2 + \frac{1}{\cos^4 \frac{\pi}{7}} = \frac{1}{\cos^4 \frac{3\pi}{7}} + \frac{1}{\cos^4 \frac{2\pi}{7}} + \frac{1}{\cos^4 \frac{\pi}{7}}. \qquad (*)$$

Gọi vế phải của $(*)$ là $A$. Ta chứng minh $A = 416$. Dễ thấy $\dfrac{\pi}{7}, \dfrac{2\pi}{7}, \dfrac{3\pi}{7}$ thỏa mãn phương trình $\cos^2 4x = \cos^2 3x$
$$\Leftrightarrow (\cos^2 x - 1)(64\cos^6 x - 80\cos^4 x + 24\cos^2 x - 1) = 0.$$

Suy ra $y_1 = \cos^2 \dfrac{\pi}{7}$, $y_2 = \cos^2 \dfrac{2\pi}{7}$, $y_3 = \cos^2 \dfrac{3\pi}{7}$ là ba nghiệm phân biệt của phương trình:
$$64t^3 - 80t^2 + 24t - 1 = 0. \qquad (**)$$

Áp dụng định lí Viét đối với $(**)$, ta được:
$$y_1 + y_2 + y_3 = \frac{5}{4}; \qquad y_1y_2 + y_2y_3 + y_3y_1 = \frac{3}{8}; \qquad y_1y_2y_3 = \frac{1}{64}.$$

Do vậy:
$$A = \frac{1}{y_1^2} + \frac{1}{y_2^2} + \frac{1}{y_3^2} = \frac{y_1^2 y_2^2 + y_2^2 y_3^2 + y_3^2 y_1^2}{y_1^2 y_2^2 y_3^2} = \frac{(y_1y_2 + y_2y_3 + y_3y_1)^2 - 2y_1y_2y_3(y_1 + y_2 + y_3)}{(y_1y_2y_3)^2} = 416.$$

Thế vào $(*)$, ta được: $S = 414 - \dfrac{1}{\cos^4 \frac{\pi}{7}}$.

Mà $-1 > -\dfrac{1}{\cos^4 \frac{\pi}{7}} > -\dfrac{1}{\cos^4 \frac{\pi}{6}} = -\dfrac{16}{9} > -2$. Do vậy $[S] = 412$.

**Nhận xét.** Còn có rất nhiều cách khác dựa trên các đẳng thức lượng giác để đưa về xét phương trình bậc 3 và hệ thức Viét liên quan đến các nghiệm của chúng. Ngoài ra, còn có bạn sử dụng máy tính để tính phần nguyên của $S$, tuy nhiên thuật toán tính gần đúng của các bạn đã không đem lại kết quả đúng. Các bạn có lời giải tốt tiêu biểu: Phạm Quang Vinh, Nguyễn Mạnh Hà (Hà Nội), Lê Quang Năm, Nguyễn Lê Lực (TP Hồ Chí Minh), Châu Công Điền, Nguyễn Bảo Điền (Tiền Giang), Ngô Quốc Tuấn (Đà Nẵng), Đồng Thanh Tùng, Đoàn Thái Sơn (Hải Phòng), Lê Duy Diễn, Nguyễn Khuyên Lân (Thanh Hóa), Vũ Duy Tuấn (Bắc Giang), Hoàng Thanh Phúc, Đặng Đức Hạnh (Nghệ An), Nguyễn Huy Cương (Phú Thọ), Trương Vĩnh Lân (Quảng Bình), Trần Huỳnh Thế Khanh (Trà Vinh), Nguyễn Phương Như (Bến Tre)...

*NGUYỄN VĂN MẬU*

---

## Bài T9/237

**Đề bài.** Ký hiệu $m_a, m_b, m_c$ là độ dài các đường trung tuyến ứng với các cạnh $a, b, c$ của một tam giác $ABC$. Chứng minh rằng:
$$1^\circ)\ \frac{a}{m_a} + \frac{b}{m_b} + \frac{c}{m_c} \ge 2\sqrt{3}; \qquad (1)$$
$$2^\circ)\ \frac{m_a}{a} + \frac{m_b}{b} + \frac{m_c}{c} \ge \frac{3\sqrt{3}}{2}. \qquad (2)$$

**Lời giải** *(của Vũ Việt Toàn, lớp 9 Toán, Hải Hậu, Nam Định và nhiều bạn khác)*.

Sử dụng công thức đường trung tuyến, ta có:
$$4m_a^2 = 2(b^2 + c^2) - a^2 = 2(a^2 + b^2 + c^2) - 3a^2$$
hay là:
$$(2m_a)^2 + (a\sqrt{3})^2 = 2(a^2 + b^2 + c^2).$$

Áp dụng bất đẳng thức Côsi cho hai số dương $2m_a$ và $a\sqrt{3}$, ta được:
$$2(2m_a \cdot a\sqrt{3}) \le 4m_a^2 + 3a^2 = 2(a^2 + b^2 + c^2),$$
hay là:
$$am_a \le \frac{a^2 + b^2 + c^2}{2\sqrt{3}} \Rightarrow \begin{cases} \dfrac{a}{m_a} \ge \dfrac{2a^2\sqrt{3}}{a^2 + b^2 + c^2} & (i) \\[8pt] \dfrac{m_a}{a} \ge \dfrac{2m_a^2\sqrt{3}}{a^2 + b^2 + c^2}. & (ii) \end{cases}$$

Do đó:
- Từ $(i)$ và hai bất đẳng thức tương tự, ta thu được bất đẳng thức $(1)$ cần tìm.
- Để ý rằng $4(m_a^2 + m_b^2 + m_c^2) = 3(a^2 + b^2 + c^2)$, từ $(ii)$ và hai bất đẳng thức tương tự, ta thu được bất đẳng thức $(2)$ cần tìm.

Dấu đẳng thức ở cả hai bất đẳng thức trên xảy ra khi và chỉ khi đồng thời ta có:
$$\frac{m_a}{a} = \frac{m_b}{b} = \frac{m_c}{c} = \frac{\sqrt{3}}{2} \Leftrightarrow \begin{cases} 4m_a^2 = 3a^2 \\ 4m_b^2 = 3b^2 \\ 4m_c^2 = 3c^2 \end{cases} \Leftrightarrow \begin{cases} b^2 + c^2 = 2a^2 \\ c^2 + a^2 = 2b^2 \\ a^2 + b^2 = 2c^2 \end{cases} \Leftrightarrow a^2 = b^2 = c^2 \Leftrightarrow a = b = c \Leftrightarrow \triangle ABC \text{ đều.}$$

**Nhận xét.**
1. Khá đông các bạn tham gia giải bài toán trên và cho lời giải đúng (có tới 149 bài giải gửi đến tòa soạn). Ngoài bạn Vũ Việt Toàn, các bạn có lời giải tốt hơn cả tiêu biểu: Nguyễn Mạnh Hà, Nguyễn Hồng Dung, Trần Thị Lê, Phạm Anh Thái (Hà Nội), Đào Ngọc Minh (Bắc Giang), Nguyễn Văn Sáng (Hưng Yên), Lê Thế Thành (Vĩnh Phúc), Vũ Mạnh Hùng (Phú Thọ), Đỗ Quang Dương (Hòa Bình), Đoàn Thái Sơn (Hải Phòng), Vũ Đức Nghĩa, Trương Minh Tuấn, Lê Đức Hân (Thanh Hóa), Nguyễn Đình Quân, Đặng Đức Hạnh (Nghệ An), Huỳnh Công Phước (Thừa Thiên – Huế), Đoàn Xuân Bình (Đà Nẵng), Trương Anh Tuấn, Phan Thanh Hải (Lâm Đồng), Nguyễn Phương Như (Bến Tre), Nguyễn Bảo Điền, Châu Công Điền (Tiền Giang), Trần Hữu Lực (Quảng Bình)...
2. Ngoài ra các bạn Nguyễn Hồng Dung, Trần Thị Lê, Phạm Anh Thái, Nguyễn Văn Sáng, Vũ Đức Nghĩa, Lê Đức Hân, Nguyễn Đình Quân và Nguyễn Mạnh Hà đã chỉ ra cách khái quát hóa bài toán trên và chứng minh đúng hai bất đẳng thức sau đây (bài toán của ta ứng với $n = 1$):
$$\left(\frac{a}{m_a}\right)^n + \left(\frac{b}{m_b}\right)^n + \left(\frac{c}{m_c}\right)^n \ge 3\left(\frac{2}{\sqrt{3}}\right)^n; \qquad \left(\frac{m_a}{a}\right)^n + \left(\frac{m_b}{b}\right)^n + \left(\frac{m_c}{c}\right)^n \ge 3\left(\frac{\sqrt{3}}{2}\right)^n.$$
3. Lời giải của nhiều bạn còn dài dòng, chưa gọn; thiếu sót chủ yếu là chưa chỉ ra cụ thể khi nào xảy ra dấu đẳng thức.
4. Một số ít bạn chứng minh $m_a \le R + R\cos A = 2R\cos^2 \dfrac{A}{2}$ và sử dụng định lí hàm sin, suy ra $\dfrac{a}{m_a} \ge 2\operatorname{tg}\dfrac{A}{2}$ và hai bất đẳng thức tương tự. Sau đó sử dụng hệ thức lượng giác $\operatorname{tg}\dfrac{A}{2}\operatorname{tg}\dfrac{B}{2} + \operatorname{tg}\dfrac{B}{2}\operatorname{tg}\dfrac{C}{2} + \operatorname{tg}\dfrac{C}{2}\operatorname{tg}\dfrac{A}{2} = 1$ ($\forall \triangle ABC$), suy ra:
$$\left(\operatorname{tg}\frac{A}{2} + \operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{C}{2}\right)^2 \ge 3\left(\operatorname{tg}\frac{A}{2}\operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{B}{2}\operatorname{tg}\frac{C}{2} + \operatorname{tg}\frac{C}{2}\operatorname{tg}\frac{A}{2}\right) = 3,$$
thu được bất đẳng thức $(1)$ cần tìm.

*NGUYỄN ĐĂNG PHÁT*

---

## Bài T10/237

**Đề bài.** Gọi $G_i$ là trọng tâm mặt đối diện với đỉnh $A_i$ của một tứ diện $A_1A_2A_3A_4$. $M$ là một điểm bất kì trong không gian và gọi $M_i$ là điểm đối xứng của $M$ qua $G_i$. Chứng minh rằng các đường thẳng $A_iM_i$ ($i = 1, 2, 3, 4$) đồng quy tại một điểm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-06-bai-t10-237.svg' | relative_url }}" alt="Tứ diện A1A2A3A4, điểm M, trọng tâm các mặt Gi và điểm đối xứng Mi đồng quy tại S">
  <figcaption>Hình vẽ bài T10/237</figcaption>
</figure>

**Lời giải 1 (Phương pháp tổng hợp).**

Gọi $A_{kl}$ là trung điểm cạnh $A_kA_l$; thế thì, theo cách xác định trọng tâm của tam giác, ta có:
$$\frac{A_{kl}G_j}{A_{kl}A_j} = \frac{A_{kl}G_i}{A_{kl}A_i} = \frac{1}{3} \Rightarrow \frac{G_iG_j}{A_jA_i} = \frac{1}{3},$$
hay là:
$$\overrightarrow{G_iG_j} = -\frac{1}{3}\overrightarrow{A_iA_j} \quad (\forall i, j). \qquad (1)$$

Mặt khác, theo giả thiết thì $G_iG_j$ là đường trung bình của tam giác $MM_iM_j$, và do đó:
$$\overrightarrow{M_iM_j} = 2\overrightarrow{G_iG_j} \quad (\forall i, j). \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra:
$$\overrightarrow{M_iM_j} = -\frac{2}{3}\overrightarrow{A_iA_j}. \qquad (3)$$

$(3)$ chứng tỏ rằng $\overrightarrow{M_iM_j}$ ngược hướng với $\overrightarrow{A_iA_j}$ và $M_iM_j = \dfrac{2}{3}A_iA_j$, nên tứ giác $A_iA_jM_iM_j$ là một hình thang với hai đáy là $A_iA_j, M_iM_j$. Bởi vậy, hai đường chéo $A_iM_i, A_jM_j$ cắt nhau tại một điểm $S$ nào đó, xác định bởi:
$$\frac{\overline{SM_i}}{\overline{SA_i}} = \frac{\overline{SM_j}}{\overline{SA_j}} = -\frac{2}{3}.$$

Chứng minh tương tự, bốn đường thẳng (nói đúng ra là bốn đoạn thẳng) $A_iM_i$ đôi một cắt nhau và ba một không đồng phẳng, vậy chúng phải đồng quy. Điểm đồng quy $S$ của chúng chia mỗi đoạn $M_iA_i$ theo tỉ số $(M_iA_i, S) = -\dfrac{2}{3}$.

**Lời giải 2 (Vectơ).**

Vì $G_i$ và $G_j$ theo thứ tự là trọng tâm của các tam giác $A_jA_kA_l$ và $A_kA_lA_i$ nên ta có:
$$\left.\begin{aligned} 3\overrightarrow{OG_i} &= \overrightarrow{OA_j} + \overrightarrow{OA_k} + \overrightarrow{OA_l} \\ 3\overrightarrow{OG_j} &= \overrightarrow{OA_i} + \overrightarrow{OA_k} + \overrightarrow{OA_l} \end{aligned}\right\} (\forall O) \Rightarrow 3\overrightarrow{G_iG_j} = \overrightarrow{A_jA_i},$$
hay là:
$$\overrightarrow{G_iG_j} = -\frac{1}{3}\overrightarrow{A_iA_j}. \qquad (4)$$

Vì $G_i$ và $G_j$ là trung điểm của các đoạn thẳng $MM_i$ và $MM_j$ nên ta có:
$$\left.\begin{aligned} 2\overrightarrow{OG_i} &= \overrightarrow{OM} + \overrightarrow{OM_i} \\ 2\overrightarrow{OG_j} &= \overrightarrow{OM} + \overrightarrow{OM_j} \end{aligned}\right\} (\forall O) \Rightarrow 2\overrightarrow{G_iG_j} = \overrightarrow{M_iM_j} \quad (\forall i, j). \qquad (5)$$

Từ $(4)$ và $(5)$ suy ra $\overrightarrow{M_iM_j} = -\dfrac{2}{3}\overrightarrow{A_iA_j}$, hay là $2\overrightarrow{A_iA_j} + 3\overrightarrow{M_iM_j} = \vec{0}$, tức là:
$$2\overrightarrow{OA_i} + 3\overrightarrow{OM_i} = 2\overrightarrow{OA_j} + 3\overrightarrow{OM_j} \quad (\forall O). \qquad (6)$$

$(6)$ chứng tỏ rằng có một điểm $S$ chung cho cả bốn đoạn thẳng $A_iM_i$ ($i = 1, 2, 3, 4$), xác định bởi:
$$2\overrightarrow{OA_i} + 3\overrightarrow{OM_i} = 5\overrightarrow{OS} \quad (i = 1, 2, 3, 4;\; \forall O). \qquad (7)$$

Vậy bốn đoạn thẳng $A_iM_i$ đồng quy tại một điểm $S$, xác định bởi hệ thức vectơ $(7)$, hay là $2\overrightarrow{SA_i} + 3\overrightarrow{SM_i} = \vec{0}$ $(7')$.

Có thể chứng minh rằng điểm đồng quy $S$ thẳng hàng với hai điểm $M$ và $G$. Thật vậy, từ $(7)$, $(5)$ và $(4)$ ta được:
$$5\overrightarrow{OS} = 2\overrightarrow{OA_i} + 3\overrightarrow{OM_i} = 2\overrightarrow{OA_i} + 3(2\overrightarrow{OG_i} - \overrightarrow{OM})$$
$$= -3\overrightarrow{OM} + 2\overrightarrow{OA_i} + 2(\overrightarrow{OA_j} + \overrightarrow{OA_k} + \overrightarrow{OA_l}) = -3\overrightarrow{OM} + 8\overrightarrow{OG} \quad (\forall O),$$
trong đó $G$ là trọng tâm tứ diện $A_1A_2A_3A_4$. Cho $O \equiv M$, ta được $5\overrightarrow{MS} = 8\overrightarrow{MG}$, hay là:
$$\overrightarrow{MS} = \frac{8}{5}\overrightarrow{MG}. \qquad (8)$$

**Lời giải 3 (Biến hình).**

Theo tính chất trọng tâm của tứ diện, nếu gọi $G$ là trọng tâm của tứ diện $A_1A_2A_3A_4$ thì ta có hệ thức $\overrightarrow{GG_i} = -\dfrac{1}{3}\overrightarrow{GA_i}$, cũng có nghĩa là:
$$G_i = V_G^{-1/3}(A_i). \qquad (9)$$

Mặt khác, theo giả thiết thì:
$$M_i = V_M^2(G_i). \qquad (10)$$

Từ $(9)$ và $(10)$ suy ra $M_i = V_M^2 \cdot V_G^{-1/3}(A_i)$, và do đó:
$$M_1M_2M_3M_4 = V_M^2 \cdot V_G^{-1/3}(A_1A_2A_3A_4). \qquad (11)$$

Nhưng $V_M^2 \cdot V_G^{-1/3} = V_S^{-2/3}$ (trong đó $S$ thẳng hàng với $M$ và $G$). Bởi vậy, bốn đường thẳng $A_iM_i$ đồng quy ở tâm vị tự $S$ của phép vị tự $V_S^{-2/3}$ tâm $S$, tỉ số $-\dfrac{2}{3} = 2 \times \left(-\dfrac{1}{3}\right)$, biến tứ diện $A_1A_2A_3A_4$ thành tứ diện $M_1M_2M_3M_4$.

**Nhận xét.** Có tới 124 bài giải gửi đến tòa soạn. Nhiều bạn có lời giải ngắn gọn hoặc khái quát hóa theo hai hướng: thay thế 4 điểm bằng hệ $n$ điểm tùy ý ($n \ge 4$), hoặc thay phép vị tự $V_M^2$ bằng $V_M^k$ với tỉ số $k$ tùy ý. Tiêu biểu: Nguyễn Mạnh Hà, Phan Tuấn Sơn, Lê Quang Tôn (Hà Nội), Vũ Duy Tuấn, Nguyễn Ngọc Sơn (Bắc Giang), Nguyễn Văn Quang, Phạm Như Ngọc (Thanh Hóa), Nguyễn Tiến Trung, Đặng Đức Hạnh (Nghệ An)...

*NGUYỄN ĐĂNG PHÁT*

---

## Bài L1/237

**Đề bài.** Cho cơ hệ như hình vẽ. Ban đầu $m_2$ được giữ cố định ở độ cao $h$ so với mặt đất. Sau đó thả cho hệ thống chuyển động không vận tốc ban đầu, $m_1$ trượt lên mặt phẳng nghiêng với hệ số ma sát $k$.
a) Tính vận tốc $v$ của $m_2$ khi nó sắp chạm đất.
b) Tính sức căng $T$ của sợi dây. Khối lượng của dây nối và ròng rọc không đáng kể.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-07-bai-l1-237.svg' | relative_url }}" alt="Cơ hệ vật m1 trên mặt phẳng nghiêng góc alpha nối qua ròng rọc với vật m2">
  <figcaption>Hình vẽ bài L1/237</figcaption>
</figure>

**Hướng dẫn giải.**

a) Muốn cho $m_2$ đi xuống, phải có $P_2 > P_{1x} + F_{\text{ms max}}$ ($P_{1x}$ là hình chiếu của $\vec{P}_1$ lên mặt phẳng nghiêng), suy ra $m_2g > m_1g\sin\alpha + km_1g\cos\alpha$ hay $m_2 > m_1(\sin\alpha + k\cos\alpha)$.

Khi $m_2$ chạm đất thì $m_2$ đi được đoạn $h$, còn $m_1$ được nâng lên được một độ cao $h_1 = h\sin\alpha$. Xét hệ cô lập gồm hai vật $m_1$ và $m_2$; chọn gốc thế năng tại mặt đất, áp dụng định luật bảo toàn năng lượng:
$$\frac{m_1 + m_2}{2}v^2 = m_2gh - m_1gh\sin\alpha - m_1gkh\cos\alpha,$$
suy ra:
$$v = \sqrt{\frac{2gh}{m_1 + m_2}\big[m_2 - m_1(\sin\alpha + k\cos\alpha)\big]}$$
với $m_2 - m_1\sin\alpha - m_1k\cos\alpha > 0$.

b) Đối với vật $m_1$ ta có $\vec{T} + \vec{N} + \vec{P}_1 + \vec{F}_{\text{ms}} = m_1\vec{a}$, chiếu lên phương chuyển động:
$$T - m_1g\sin\alpha - m_1gk\cos\alpha = m_1a. \qquad (1)$$

Đối với vật $m_2$ ta có $\vec{T}' + \vec{P}_2 = m_2\vec{a}$, chiếu lên phương thẳng đứng hướng xuống:
$$m_2g - T = m_2a. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra:
$$a = \frac{g(m_2 - m_1k\cos\alpha - m_1\sin\alpha)}{m_1 + m_2},$$
và:
$$T = m_2(g - a) = \frac{m_1m_2}{m_1 + m_2}g(1 + \sin\alpha + k\cos\alpha).$$

*Lưu ý.* Có thể giải câu a) bằng phương pháp động lực học như ở câu b) với $v = \sqrt{2ah}$.

**Nhận xét.** Các em có lời giải đầy đủ và đúng tiêu biểu: Lê Tự Duy Phong (Đà Nẵng), Dương Lê Nam (Quảng Bình), Lê Trần Thế Duy (Quảng Ngãi), Bùi Quang Hưng, Nguyễn Văn Tần, Trần Ngọc Hiền, Nguyễn Nghĩa Lâm (Nghệ An), Nguyễn Đăng Trung (Yên Bái), Lưu Văn Mạnh (Thanh Hóa), Phạm Văn Tập (Hải Phòng), Vũ Xuân Vinh (Hải Dương), Nguyễn Trung Dũng (Nam Định)...

*MAI ANH*

---

## Bài L2/237

**Đề bài.** Cho mạch điện như hình vẽ: $R_1 = 14r$; $R_2 = 4r$; $R_3 = 18r$; $R_4 = 9r$; $R_A = r$. Bỏ qua điện trở dây nối và khóa $K$. Khi $K$ đóng $R_5$ có công suất tiêu thụ cực đại và ampe kế chỉ $2\text{A}$. Xác định số chỉ ampe kế khi $K$ mở.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-08-bai-l2-237.svg' | relative_url }}" alt="Mạch điện với nguồn E, r, các điện trở R1 đến R5, ampe kế A và khóa K">
  <figcaption>Hình vẽ bài L2/237</figcaption>
</figure>

**Hướng dẫn giải.**

Khi $K$ đóng, mạch ngoài có sơ đồ:
$$[(R_5 \text{ nt } R_A) \parallel (R_2 \text{ nt } (R_3 \parallel R_4))] \text{ nt } R_1.$$

Khi đó:
$$R_{AB} = \frac{10r(R_5 + r)}{R_5 + 11r}, \qquad I = \frac{E}{R_{AB} + R_1 + r}$$
và dòng qua ampe kế:
$$I_A = \frac{U_{AB}}{R_5 + R_A} = \frac{2E}{5(R_5 + 7r)}.$$

Công suất tiêu thụ trên $R_5$ là $P = I_A^2 \cdot R_5$, nó đạt cực đại khi $R_5 = 7r$.

Từ đó $I_A = \dfrac{2E}{70r}$. Theo đề bài $I_A = 2\text{A}$, suy ra $E = 70r$.

Khi $K$ mở, mạch ngoài có sơ đồ:
$$R_1 \text{ nt } R_3 \text{ nt } [R_2 \parallel (R_4 \text{ nt } R_5 \text{ nt } R_A)].$$

Khi đó $R_{AC} = \dfrac{68}{21}r$ và dòng điện mạch chính:
$$I' = \frac{E}{R_{AC} + R_1 + R_3 + r} = \frac{1470}{761}\text{ (A)}.$$

Dòng điện qua ampe kế bây giờ bằng:
$$I_A' = \frac{U_{AC}}{R_5 + R_A + R_4} = \frac{280}{761} \approx 0{,}37\text{A}.$$
*(Chú thích: bản in gốc in nhầm mẫu số $760$ thay vì $761$; giá trị gần đúng vẫn là $0{,}37\text{A}$.)*

**Nhận xét.** Các em có lời giải đúng và gọn tiêu biểu: Ông Quang Thái (Long An), Trần Nam Dũng, Nguyễn Nghĩa Lâm (Nghệ An), Nguyễn Trung Dũng (Nam Định), Trần Huỳnh Thế Khanh (Trà Vinh), Vũ Kỳ Nam (Đắk Lắk), Ngô Văn Mẫn (Huế), Lý Minh Hiếu (Thái Bình), Đỗ Giao Tiến (Thanh Hóa), Phạm Quốc Hùng (Quảng Nam), Bùi Văn Thành (Yên Bái), Đàm Hữu Thu (Phú Yên), Trần Hữu Lực (Quảng Bình)...

*MAI ANH*
