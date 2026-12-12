---
layout: thtt_article
title: "Sử dụng máy tính Casio - fx 570VN Plus trong việc hỗ trợ giải phương trình vô tỷ"
slug: 10-su-dung-may-tinh-casio-fx-570vn-plus-ho-tro-giai-phuong-trinh-vo-ty
section: "Diễn đàn dạy học Toán"
author: "Vũ Sỹ Minh (GV THPT Tiên Du số 1, Bắc Ninh)"
issue: 467
month: "05"
year: 2016
magazine_pages: "28–31"
pages: [30, 31, 32, 33]
lang: vi
permalink: /thtt/467/10-su-dung-may-tinh-casio-fx-570vn-plus-ho-tro-giai-phuong-trinh-vo-ty/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/photos/header-dien-dan-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

*Một trong những bài toán khó thường gặp ở bậc phổ thông là bài toán giải phương trình vô tỷ. Được biết máy tính Casio fx 570 vn plus có chức năng `SHIFT` `SOLVE` tìm nghiệm gần đúng của phương trình, với mong muốn khai thác được chức năng này của máy tính trong việc hỗ trợ giải phương trình vô tỷ, bài viết sẽ trình bày quy trình sử dụng máy tính Casio fx 570 vn plus trong việc hỗ trợ giải phương trình vô tỷ. Nhờ máy tính cầm tay, cụ thể là máy Casio fx 570 vn plus mà nhiều phương trình vô tỷ được giải một cách một cách nhanh gọn và chính xác.*

## 1. Sử dụng máy tính Casio fx 570vn plus dò tìm được duy nhất một nghiệm hữu tỷ của phương trình vô tỷ

**Bài toán 1** *(Đề HSG Quốc gia năm 1995).* Giải phương trình:

$$x^3 - 3x^2 - 8x + 40 - 8\sqrt[4]{4x + 4} = 0.$$

**Phân tích.** Dùng phím `ALPHA` nhập phương trình trên máy tính: $X^3 - 3X^2 - 8X + 40 - 8\sqrt[4]{4X + 4} = 0$.
- Bấm `=` `=` (lưu phương trình và để sử dụng ở bước sau).
- Bấm `SHIFT` `SOLVE` (màn hình hiện `Solve for X`), bấm `=` $\rightarrow$ máy báo $X = 3$, `L-R = 0`.
- Bấm `SHIFT` `STO` `A` (lưu `Ans → A = 3`).
- Dùng phím `▲` `ALPHA` nhập phương trình: $\dfrac{X^3 - 3X^2 - 8X + 40 - 8\sqrt[4]{4X + 4}}{X - A} = 0$.
- Bấm `SHIFT` `SOLVE`, bấm `=` `=` $\rightarrow$ máy báo `Can't Solve` (tức là PT không có nghiệm khác $3$).
- Bấm $\sqrt[4]{4A + 4}$ `=` $\rightarrow$ kết quả là $2$. Vậy ta nhóm $\sqrt[4]{4x + 4} - 2 = 0$.

**Lời giải.** ĐK: $\begin{cases} x + 1 \ge 0 \\ x^3 - 3x^2 - 8x + 40 \ge 0. \end{cases}$

$$\text{PT} \Leftrightarrow x^3 - 3x^2 - 8x + 24 = 8\left(\sqrt[4]{4x + 4} - 2\right)$$

$$\Leftrightarrow (x - 3)(x^2 - 8) = 8\left(\frac{4x - 12}{m^3 + 2m^2 + 2^2 m + 2^3}\right) \quad \left(\text{với } m = \sqrt[4]{4x + 4}\right)$$

$$\Leftrightarrow \left[\begin{array}{l} x = 3 \\ x^2 - 8 = \dfrac{32}{m^3 + 2m^2 + 2^2 m + 2^3} \quad (*). \end{array}\right.$$

Ta có $x = 3$ là nghiệm của $(*)$. Khi $x > 3$ thì $\text{VT}(*) > 1 > \text{VP}(*)$. Khi $-1 \le x < 3$ thì $\text{VT}(*) < 1 < \text{VP}(*)$.

Vậy phương trình có nghiệm duy nhất $x = 3$.

*Nhận xét.* Bài toán trên có thể giải theo phương pháp đánh giá khá phức tạp theo bất đẳng thức Cauchy:

$$8\sqrt[4]{4x + 4} = \sqrt[4]{2^4 \cdot 2^4 \cdot 2^4 (4x + 4)} \le \frac{3 \cdot 2^4 + 4x + 4}{4} = x + 13$$

$$\Rightarrow x^3 - 3x^2 - 8x + 40 \le x + 13 \Leftrightarrow (x - 3)^2(x + 3) \le 0 \Leftrightarrow x = 3.$$

Thử lại thấy $x = 3$ là nghiệm.

## 2. Sử dụng máy tính Casio fx 570vn plus dò tìm được ít nhất một nghiệm vô tỷ của phương trình vô tỷ

Khi đó ta thêm bớt các đại lượng trong phương trình để nhân liên hợp khử căn thức và xuất hiện nhân tử chung.

**Bài toán 2** *(Đề thi HSG TP. Hồ Chí Minh năm 2004 – 2005).* Giải phương trình sau:

$$x^3 - 4x^2 - 5x + 6 = \sqrt[3]{7x^2 + 9x - 4} \quad (1).$$

**Phân tích.** Dùng phím `ALPHA` nhập phương trình $X^3 - 4X^2 - 5X + 6 - \sqrt[3]{7X^2 + 9X - 4} = 0$.
- Bấm `=` `=` `=` (lưu phương trình).
- Bấm `SHIFT` `SOLVE`, bấm `=` $\rightarrow$ được $X = 0{,}6180339887$, lưu vào `A` (`SHIFT` `STO` `A`).
- Chia cho $(X - A)$, bấm `SHIFT` `SOLVE`, `=` `=` $\rightarrow$ được $X = -1{,}618033989$, lưu vào `B` (`SHIFT` `STO` `B`).
- Chia cho $(X - A)(X - B)$, bấm `SHIFT` `SOLVE`, `=` `=` `=` $\rightarrow$ được $X = 5$, lưu vào `C` (`SHIFT` `STO` `C`).
- Chia cho $(X - A)(X - B)(X - C)$, bấm `SHIFT` `SOLVE`, `=` `=` `=` `=` $\rightarrow$ máy báo `Can't Solve` (PT không còn nghiệm khác $A, B, C$ và ta ưu tiên tìm nghiệm gần đúng $A, B$ trước).
- Bấm `A` `+` `B` `=` $\rightarrow -1$; bấm `A` `×` `B` `=` $\rightarrow -1$. Suy ra $A, B$ là hai nghiệm của PT: $x^2 + x - 1 = 0$.

*Cách 1.* Dùng chức năng `MODE` `5` `1`. Chọn $a, b$: $x^3 - 4x^2 - 5x + 6 - (ax + b) = 0$ nhận $A, B$ là nghiệm. Ta giải hệ:

$$\begin{cases} Aa + b = A^3 - 4A^2 - 5A + 6 \\ Ba + b = B^3 - 4B^2 - 5B + 6 \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ b = 1. \end{cases}$$

Ta nhóm $x^3 - 4x^2 - 5x + 6 - (x + 1)$.

*Cách 2.* Dùng chức năng `MODE` `7`. Chọn $a, b$: $\sqrt[3]{7x^2 + 9x - 4} - (ax + b) = 0$ nhận $A$ là nghiệm. Tức là chọn $a, b$: $\sqrt[3]{7A^2 + 9A - 4} - aA = b$. Bấm `MODE` `7`, nhập $F(X) = \sqrt[3]{7A^2 + 9A - 4} - AX$, chọn `Start? -9`, `End? 9`, `Step? 1`. Chọn $X = 1; F(X) = 1 \Rightarrow 1 = \sqrt[3]{7A^2 + 9A - 4} - A \Leftrightarrow \sqrt[3]{7A^2 + 9A - 4} - (A + 1) = 0$, ta nhóm $\sqrt[3]{7x^2 + 9x - 4} - (x + 1)$.

**Lời giải.**

$$\text{PT} \Leftrightarrow x^3 - 4x^2 - 6x + 5 = \sqrt[3]{7x^2 + 9x - 4} - (x + 1)$$

$$\Leftrightarrow x^3 - 4x^2 - 6x + 5 = \frac{7x^2 + 9x - 4 - (x + 1)^3}{a^2 + ab + b^2} \quad \left(\text{với } a = \sqrt[3]{7x^2 + 9x - 4}, \ b = x + 1\right)$$

$$\Leftrightarrow (x^3 - 4x^2 - 6x + 5)\left(1 + \frac{1}{a^2 + ab + b^2}\right) = 0 \Leftrightarrow x^3 - 4x^2 - 6x + 5 = 0 \Leftrightarrow \left[\begin{array}{l} x = 5 \\ x = \dfrac{-1 \pm \sqrt{5}}{2}. \end{array}\right.$$

*Nhận xét.* Cách giải 1 có ưu điểm là tìm được hệ số $a, b$ khi chúng ở dạng hữu tỷ phức tạp nhưng phải dò tìm đủ $2$ nghiệm là liên hợp của phương trình. Trong cách giải 2, chỉ cần dò tìm $1$ nghiệm gần đúng của phương trình vô tỷ nhưng thường chỉ thực hiện được khi các hệ số cần tìm trong hàm $F(X)$ là số nguyên hay số hữu tỷ đơn giản. Ngoài ra, phương trình trên có thể giải bằng đặt $y = \sqrt[3]{7x^2 + 9x - 4}$ để đưa về hệ $2$ ẩn $x, y$. Tuy nhiên ta phải sử dụng phương pháp hàm số để giải hệ này. Đồng thời, nếu lập phương hai vế để đưa phương trình về phương trình bậc $9$ thì ta biến đổi được về phương trình tích dạng $(x - 5)(x^2 + x - 1)f(x) = 0$ với bậc $f(x)$ bằng $6$.

**Bài toán 3.** Giải phương trình sau:

$$4\sqrt{x + 3} + \sqrt{4 - x} = x^2 - 4.$$

**Phân tích.** Dùng phím `ALPHA` nhập phương trình $4\sqrt{X + 3} + \sqrt{4 - X} - X^2 + 4 = 0$.
- Bấm `=` `=`, rồi `SHIFT` `SOLVE`, `=` $\rightarrow X = 3{,}854101966$, lưu vào `A`.
- Chia cho $(X - A)$, bấm `SHIFT` `SOLVE`, `=` `=` $\rightarrow X = -2{,}854101966$, lưu vào `B`.
- Chia cho $(X - A)(X - B)$, bấm `SHIFT` `SOLVE`, `=` `=` `=` $\rightarrow$ `Can't Solve` (không còn nghiệm khác $A, B$).
- Bấm `A + B = 1`, `AB = -11` $\Rightarrow A, B$ là hai nghiệm của PT: $x^2 - x - 11 = 0$.
- Chọn $a, b$ sao cho $\sqrt{x + 3} - (ax + b) = 0$ nhận $A, B$ là nghiệm:

$$\begin{cases} Aa + b = \sqrt{A + 3} \\ Ba + b = \sqrt{B + 3} \end{cases} \Leftrightarrow \begin{cases} a = \dfrac{1}{3} \\ b = \dfrac{4}{3}. \end{cases}$$

Ta nhóm $\sqrt{x + 3} - \left(\dfrac{1}{3}x + \dfrac{4}{3}\right)$.
- Chọn $c, d$ sao cho $\sqrt{4 - x} - (cx + d) = 0$ nhận $A, B$ là nghiệm:

$$\begin{cases} Ac + d = \sqrt{4 - A} \\ Bc + d = \sqrt{4 - B} \end{cases} \Leftrightarrow \begin{cases} c = -\dfrac{1}{3} \\ d = \dfrac{5}{3}. \end{cases}$$

Ta nhóm $\sqrt{4 - x} - \left(-\dfrac{1}{3}x + \dfrac{5}{3}\right)$.

**Lời giải.** ĐK: $\left[\begin{array}{l} -3 \le x \le -2 \\ 2 \le x \le 4. \end{array}\right.$

$$\text{PT} \Leftrightarrow 4\left(\sqrt{x + 3} - \frac{x + 4}{3}\right) + \left(\sqrt{4 - x} - \frac{5 - x}{3}\right) = x^2 - x - 11$$

$$\Leftrightarrow \frac{4}{3}\left(3\sqrt{x + 3} - (x + 4)\right) + \frac{1}{3}\left(3\sqrt{4 - x} - (5 - x)\right) = x^2 - x - 11$$

$$\Leftrightarrow \frac{4}{3}\left(\frac{9(x + 3) - (x + 4)^2}{3\sqrt{x + 3} + (x + 4)}\right) + \frac{1}{3}\left(\frac{9(4 - x) - (5 - x)^2}{3\sqrt{4 - x} + (5 - x)}\right) = x^2 - x - 11$$

$$\Leftrightarrow \frac{4}{3}\left(\frac{-x^2 + x + 11}{3\sqrt{x + 3} + x + 4}\right) + \frac{1}{3}\left(\frac{-x^2 + x + 11}{3\sqrt{4 - x} + 5 - x}\right) = x^2 - x - 11$$

$$\Leftrightarrow \left[\begin{array}{l} \dfrac{4}{3}\left(\dfrac{-1}{3\sqrt{x + 3} + x + 4}\right) + \dfrac{1}{3}\left(\dfrac{-1}{3\sqrt{4 - x} + 5 - x}\right) = 1 \\ x^2 - x - 11 = 0 \end{array}\right. \Leftrightarrow x = \frac{1 \pm 3\sqrt{5}}{2} \quad (\text{thỏa mãn ĐK})$$

(PT còn lại vô nghiệm vì $\text{VT} < 0 < \text{VP}$). Vậy PT đã cho có $2$ nghiệm phân biệt $x = \dfrac{1 \pm 3\sqrt{5}}{2}$.

Như vậy, nhờ công cụ hỗ trợ đắc lực là máy tính bỏ túi mà đã hình thành cách giải ngắn gọn cho nhiều bài toán giải phương trình vô tỉ phức tạp. Tuy nhiên cách giải vẫn chưa hiệu quả đối với các phương trình vô tỷ vô nghiệm hoặc có nghiệm phức tạp chứa liên tiếp nhiều căn thức hoặc có nghiệm biểu diễn dạng lượng giác,...

## 3. Bài tập tự luyện

Bạn đọc có thể sử dụng máy tính Casio fx 570 vn plus hỗ trợ để giải các phương trình sau:
1. $8x^3 - 13x^2 + 7x = (x + 1)\sqrt[3]{3x^2 - 2}$
2. $2x^2 - x - \dfrac{1}{8} = \sqrt[3]{\dfrac{9}{8x^2} + \dfrac{1}{x} - 1}$
3. $\sqrt{5x - 1} + \sqrt[3]{9 - x} = 2x^2 + 3x - 1$
4. $-2x^3 + 10x^2 - 17x + 8 = 2x^2\sqrt[3]{5x - x^3}$
5. $\sqrt{x} + \sqrt{1 - x^2} = \sqrt{2 - 3x - 4x^2}$
6. $\sqrt[3]{81x - 8} = x^3 - 2x^2 + \dfrac{4}{3}x - 2$
7. $4\sqrt[4]{27(x + 1)} = x^3 + x^2 - 15x + 30$
8. $\sqrt[3]{12x^2 + 46x - 15} - \sqrt[3]{x^3 - 5x + 1} = 2(x + 1)$
9. $x^4 + 2x^3 + x^2 - 2x + 1 = (x^3 + x)\sqrt{\dfrac{1 - x^2}{x}}$
10. $\sqrt{3 + 2x - x^2} = (2 - \sqrt{x + 1})^2$.
