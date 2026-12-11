---
layout: thtt_article
title: "Đề thi vào lớp 10 chuyên Toán năm 1992–1993 của Trường Đại học Tổng hợp Hà Nội"
slug: "06-de-thi-vao-lop-10-chuyen-toan-dhthhn-1992-1993"
section: "Đề thi tuyển sinh"
author: "Đặng Hùng Thắng"
issue: 192
month: "6"
year: 1993
magazine_pages: "12"
lang: vi
permalink: /thtt/192/06-de-thi-vao-lop-10-chuyen-toan-dhthhn-1992-1993/
---

*(Vòng 2 — Thời gian 180 phút)*

## Đề bài

**Câu I.**
a) Tìm tất cả các số nguyên $n$ để $n^4 + 2n^3 + 2n^2 + n + 7$ là số chính phương.
b) Cho $a, b, c > 0$ và $a + b + c \le 1$. Chứng minh rằng:
$$\frac{1}{a^2 + 2bc} + \frac{1}{b^2 + 2ca} + \frac{1}{c^2 + 2ab} \ge 9.$$

**Câu II.** Cho $a$ là tổng các chữ số của $(2^9)^{1945}$, $b$ là tổng các chữ số của $a$. Tìm tổng các chữ số của $b$.

**Câu III.** Cho tam giác $ABC$. Giả sử đường phân giác trong và ngoài của góc $A$ cắt đường thẳng $BC$ tại $D$ và $K$ tương ứng. Chứng minh rằng nếu $AD = AK$ thì $AB^2 + AC^2 = 4R^2$, trong đó $R$ là bán kính đường tròn ngoại tiếp tam giác $ABC$.

**Câu IV.** Trong mặt phẳng kẻ $1992$ đường thẳng sao cho không có $2$ đường nào song song và không có $3$ đường nào đồng quy. Tam giác tạo bởi $3$ đường thẳng trong số các đường thẳng đã cho gọi là *"tam giác xanh"* nếu nó không bị đường thẳng nào trong số các đường thẳng còn lại cắt.
a) Chứng minh số tam giác xanh không ít hơn $664$.
b) Chứng minh kết luận mạnh hơn: Số tam giác xanh không ít hơn $1328$.

**Câu V.** Có $41$ thành phố được nối với nhau bằng các đường chỉ đi được một chiều. Biết rằng từ mỗi thành phố có đúng $16$ đường đến các thành phố khác và đúng $16$ đường từ các thành phố khác đến nó. Giữa hai thành phố bất kỳ không có quá một con đường của mạng đường nói trên. Chứng minh rằng từ một thành phố bất kỳ $A$ đều có thể đi đến một thành phố bất kỳ $B$ mà chỉ đi qua nhiều nhất hai thành phố trung gian.

## Lời giải

### Câu I
a) Đặt $a_n = n^4 + 2n^3 + 2n^2 + n + 7$. Ta có:
$$a_n - (n^2 + n)^2 = n^2 + n + 7 > 0 \quad \forall n,$$
và
$$(n^2 + n + 1)^2 - a_n = n^2 + n - 6 = (n - 2)(n + 3) > 0 \quad \text{với } n > 2 \text{ hoặc } n < -3.$$
Vậy $(n^2 + n)^2 < a_n < (n^2 + n + 1)^2$ nếu $n > 2$ hoặc $n < -3$; với $n$ đó $a_n$ không là chính phương. Thử trực tiếp $n = -3, -2, -1, 0, 1, 2$, ta thấy với $n = -3$ và $n = 2$ thì $a_n$ là số chính phương.

b) Đặt $x = a^2 + 2bc$, $y = b^2 + 2ac$, $z = c^2 + 2ab$. Ta dễ dàng chứng minh được
$$(x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \ge 9,$$
suy ra
$$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge \frac{9}{x + y + z} \ge 9,$$
vì $x + y + z = (a + b + c)^2 \le 1$.

### Câu II
Ta có $(2^9)^{1945} = 8^{5835} < 10^{5835}$. Vậy số $(2^9)^{1945}$ không có quá $5835$ chữ số. Suy ra $a \le 9 \cdot 5835 = 52515$. Suy ra $b \le 5 + 4 \times 9 = 41$. Gọi $c$ là tổng các chữ số của $b$, suy ra $c < 4 + 9 = 13$.

Nhận xét rằng một số thì đồng dư với tổng các chữ số của nó theo $\bmod 9$. Ta có:
$$(2^9)^{1945} = 8^{5835} \equiv (-1)^{5835} \equiv -1 \equiv 8 \pmod 9.$$
Do đó $a \equiv b \equiv c \equiv 8 \pmod 9$. Vì $0 < c < 13$ nên $c = 8$.

### Câu III

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/figures/fig-dh-tong-hop-c3.svg' | relative_url }}" alt="Hình vẽ Câu III Đề thi vào lớp 10 chuyên Toán ĐHTH Hà Nội">
  <figcaption>Hình vẽ Câu III</figcaption>
</figure>

Kẻ đường kính $BE$ của đường tròn ngoại tiếp $\triangle ABC$. $\triangle BAE$ vuông tại $A \Rightarrow AB^2 + AE^2 = 4R^2$. Vậy bài toán được chứng minh nếu ta chứng minh được $AE = AC$.

Ta có $\triangle ADK$ vuông cân tại $A$ nên $\widehat{ADC} = 45^\circ$ (hoặc $\widehat{ADB} = 45^\circ$, xét tương tự). Gọi $Z$ là giao điểm thứ hai của tia $AD$ với đường tròn ngoại tiếp. Vậy:
$$\operatorname{sđ}\frac{\widehat{BZ} + \widehat{AC}}{2} = 45^\circ.$$
Mà $\operatorname{sđ}\dfrac{\widehat{BE}}{2} = 90^\circ$ nên
$$\operatorname{sđ}\frac{\widehat{ZC} + \widehat{AE}}{2} = 45^\circ.$$
Vì $\widehat{BZ} = \widehat{ZC}$ nên $\widehat{AC} = \widehat{AE}$, hay $AE = AC$.

### Câu IV
a) Lấy một đường thẳng $d$ bất kỳ. Xét các giao điểm của các đường thẳng khác $d$. Tồn tại một giao điểm gần $d$ nhất, chẳng hạn $A$ là giao của $d_1$ và $d_2$. Xét $\triangle ABC$ tạo bởi $d, d_1, d_2$. Dễ thấy $\triangle ABC$ là tam giác xanh. Như vậy với mọi đường thẳng $d$ có tương ứng một tam giác xanh. Mọi tam giác xanh tương ứng với nhiều nhất là $3$ đường thẳng. Vậy số tam giác xanh không ít hơn $1992 : 3 = 664$.

b) Trước hết ta chứng minh rằng chỉ có nhiều nhất hai đường thẳng mà tất cả các giao điểm của các đường còn lại nằm về một phía. Thật vậy, giả sử có ba đường $d_1, d_2, d_3$ như vậy. Xét đường thẳng $d_4$. Gọi $M_1, M_2, M_3$ là giao của $d_4$ với $d_1, d_2, d_3$. Nếu $M_2$ ở giữa $M_1, M_3$ thì $M_1$ và $M_3$ ở về hai phía của $d_2$: mâu thuẫn. Vậy ta có ít nhất $1990$ đường thẳng mà mỗi đường về hai phía đều có các giao điểm của các đường còn lại. Lý luận tương tự như câu a) ta thấy mỗi đường này tương ứng với $2$ tam giác xanh. Vậy $1992$ đường sẽ tương ứng với ít nhất $1990 \times 2 + 2 = 3982$ tam giác xanh. Mỗi tam giác xanh tương ứng với nhiều nhất $3$ đường. Vậy số tam giác xanh ít nhất là
$$\left[\frac{3982}{3}\right] + 1 = 1328.$$

### Câu V
Xét hai thành phố $A$ và $B$ bất kỳ. Nếu $A$ trực tiếp đến $B$ hoặc tồn tại $C$ để $A$ đến $B$ qua $C$ thì bài toán được chứng minh. Giả sử điều trên không xảy ra.

Gọi $16$ thành phố mà $A$ trực tiếp đến được là $A_1, \dots, A_{16}$ và $16$ thành phố có đường vào $B$ là $B_1, \dots, B_{16}$. Rõ ràng $B_i \neq A_j$. Giả sử $C_1, \dots, C_7$ là $7$ thành phố còn lại ($41 - 2 - 16 - 16 = 7$).

Tổng số các con đường xuất phát từ $A_i$ và kết thúc ở $A_k$ tối đa là $\dfrac{16 \times 15}{2} = 8 \times 15$.
Tổng số các con đường xuất phát từ $A_i$ và kết thúc ở $C_k$ tối đa là $16 \times 7$.
Vậy tổng số các con đường xuất phát từ $A_i$ mà kết thúc ở $A_k$ hoặc $C_j$ nhiều nhất là $16 \cdot 7 + 8 \cdot 15 = 8 \cdot 29$.
Mặt khác tổng số các con đường xuất phát từ các $A_i$ là $16 \times 16 = 8 \cdot 32 > 8 \cdot 29$. Vậy phải có ít nhất một con đường xuất phát từ $A_i$ và kết thúc ở $B_k$ (vì $A_i$ không nối trực tiếp tới $B$ và cũng không nối ngược về $A$ nếu có thì cùng lắm $16$ đường — *lưu ý*: ngay cả khi tính thêm tối đa $16$ đường từ $A_i$ về $A$ thì $8 \cdot 29 + 16 = 8 \cdot 31 < 8 \cdot 32$, vẫn còn dư ít nhất $8$ đường nối $A_i \to B_k$). Vậy $A$ đến được $B$ thông qua hai thành phố trung gian $A_i$ và $B_k$.
