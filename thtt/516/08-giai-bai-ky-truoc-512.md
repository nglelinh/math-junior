---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/512 – T12/512, L1/512 – L2/512)"
slug: "08-giai-bai-ky-truoc-512"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 516
month: 6
year: 2020
magazine_pages: "23–32"
lang: vi
permalink: /thtt/516/08-giai-bai-ky-truoc-512/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

**Bài T1/512.** *Tìm tất cả các số tự nhiên $N$ biết rằng tổng tất cả các ước số của $N$ bằng $2N$ và tích tất cả các ước số của $N$ bằng $N^2$.*

*Lời giải.* Chú ý: 1) Nếu $a$ là ước số của số nguyên $N > 1$ mà $1 < a < N$ thì $N = ab$ và $b$ cũng là ước số của $N$ mà $1 < b < N$.

2) Nếu $a > 1$ là ước số nhỏ nhất của số nguyên $N > 1$ thì $a$ là số nguyên tố vì nếu $a$ là hợp số thì $a = bc$ với ước số $b$ của $a$ thỏa mãn $1 < b < a$ và $b$ là ước số của $N$, trái giả thiết.

3) Khi nói đến số các ước số của một số ta phải hiểu đó là các ước phân biệt.

Trở lại bài toán. Ta không xét số $N = 0$ vì số $0$ có vô hạn ước số. Số $N$ khác $1$ vì tổng tất cả các ước số của $N = 1$ bằng $1$, khác $2N = 2$. Xét $N > 1$.

- Nếu $N$ có đúng hai ước số thì ước số nhỏ hơn $N$ là $1$ và $N$ là số nguyên tố, tích tất cả các ước số của $N$ bằng $1 \cdot N = N^2$, suy ra $N = 1$, trái giả thiết $N > 1$.
- Nếu $N$ có đúng ba ước số, gọi $a$ là ước số nhỏ nhất của $N$ mà $1 < a < N$ thì $a$ là số nguyên tố và $N = ab$. Do $N$ chỉ có đúng $3$ ước số nên ước số $b = a$ và $N = a^2$. Tích tất cả các ước số của $N$ bằng $a^3 = 1 \cdot a \cdot N = N^2 = a^4$, suy ra $a = 1$, trái giả thiết $a > 1$.
- Nếu $N$ có đúng bốn ước số, gọi $a$ là ước số nhỏ nhất của $N$ mà $1 < a < N$ thì $a$ là số nguyên tố, $N = ab$ và $b$ cũng là ước số của $N$ mà nhỏ hơn $N$ (nếu $b = a$ thì $N$ có đúng ba ước số), lúc đó $1 < a < b < N$. Tổng tất cả các ước số của $N$ bằng $1 + a + b + ab = 1 + a + b + N = 2N = 2ab$, suy ra $1 + a + b = ab$, nên $ab - a - b + 1 = 2$, do đó $a(b - 1) - (b - 1) = 2$, dẫn đến $(a - 1)(b - 1) = 2$, suy ra $a - 1 = 1$ và $b - 1 = 2$, tức là $a = 2$ và $b = 3$, lúc đó $N = ab = 6$ và tổng tất cả các ước số của $N$ bằng $1 + 2 + 3 + 6 = 12 = 2 \cdot 6$. Tích tất cả các ước số của $N$ bằng $1 \cdot 2 \cdot 3 \cdot 6 = 36 = 6^2$, thỏa mãn yêu cầu đề bài.
- Nếu $N$ có nhiều hơn bốn ước số, gọi $a$ là ước số nhỏ nhất của $N$ ($a \ne 1$) và $c$ là ước số lớn nhất của $N$ ($c \ne N$) thì tồn tại ít nhất một ước số $b$ thỏa mãn $1 < a < b < c < N$. Từ đó $N = ad$, do $a$ là ước số nhỏ nhất của $N$ thì $d$ là ước số lớn nhất của $N$ nên $d = c$ và $N = ac$. Lúc đó tích tất cả các ước số của $N$ bằng $a^2 c^2 = N^2 = 1 \cdot a \cdot b \dots c \cdot N \ge abcac = a^2 c^2 b$, suy ra $b = 1$, trái giả thiết $b > a > 1$.

Vậy bài toán có một nghiệm là $N = 6$.

*Nhận xét.* Nhiều bạn cho đáp số đúng nhưng lập luận để bài toán có đúng một nghiệm thì chưa chặt chẽ, hoặc quá dài (vì chưa khai thác tính chất ước số nhỏ nhất, ước số lớn nhất của $N$). Các bạn sau có lời giải đúng: **Vĩnh Phúc:** *Nguyễn Huy Hoàng Sơn*, 6A2, THCS Yên Lạc, Yên Lạc; **Hà Nội:** *Hoàng Tuấn Anh*, 6T, THPT Lương Thế Vinh; **Quảng Trị:** *Võ Nguyên Thắng*, 6A, THCS Trưng Vương, TP. Đông Hà; **Sóc Trăng:** *Lê Ngọc Xuân Thơ*, 6A3, THCS Kế An, Kế Sách.

*NGUYỄN VIỆT HẢI*

---

**Bài T2/512.** *Cho $a, b, c$ là các số tự nhiên thỏa mãn $\dfrac{a}{3} = \dfrac{b}{5} = \dfrac{c}{7}$. Chứng minh rằng*

$$\frac{2019b - 2020a}{2019c - 2020b} > 1.$$

*Lời giải.* Trước hết ta thấy khi $a = b = c = 0$ thì biểu thức $\dfrac{2019b - 2020a}{2019c - 2020b}$ không xác định, cho nên bài toán cần thêm điều kiện là $a, b, c$ là các số nguyên dương. Sau đây là lời giải của nhiều bạn.

Đặt $\dfrac{a}{3} = \dfrac{b}{5} = \dfrac{c}{7} = k > 0$, khi đó có $a = 3k, b = 5k, c = 7k$. Ta có:

$$\frac{2019b - 2020a}{2019c - 2020b} = \frac{2019 \cdot 5k - 2020 \cdot 3k}{2019 \cdot 7k - 2020 \cdot 5k} = \frac{4035k}{4033k} = \frac{4035}{4033} > 1.$$

*Nhận xét.* Các bạn sau đây có lời giải đúng: **Hà Nội:** *Hoàng Tuấn Anh*, 6T THCS Lương Thế Vinh, *Ngô Uyển Nhi*, 7A5, THCS Phương Liệt, Thanh Xuân, *Đặng Gia Khoa*, 6M1, Trường PT liên cấp Lê Quý Đôn, Q. Nam Từ Liêm; **Hà Tĩnh:** *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân; **Hưng Yên:** *Lê Tuấn Nghĩa*, 7C, THCS Đoàn Thị Điểm, Yên Mỹ, *Nguyễn Tuấn Hải*, 7B, THCS Nguyễn Tất Thành, TP. Hưng Yên; **Nghệ An:** *Hồ Phương Lê*, 7A, THCS Hồ Xuân Hương, Quỳnh Lưu, *Nguyễn Cảnh Nam Khánh, Trần Nam Khánh, Lê Văn Quang Hiếu, Lê Văn Hải Phú, Nguyễn Hằng Nga*, 7D, Vương Viết Lượng, *Nguyễn Văn Mạnh*, 7A, *Nguyễn Đăng Quang, Nguyễn Hải Triều*, 6B, THCS Lý Nhật Quang, Đô Lương; **Phú Thọ:** *Đỗ Ngọc Tiến*, 7A3, THCS Lâm Thao, Lâm Thao; **Quảng Ngãi:** *Võ Hữu Thanh Thảo*, 6B, THCS Phạm Văn Đồng, Hành Phước, Nghĩa Hành; **Sóc Trăng:** *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách; **Thái Nguyên:** *Đồng Hoàng Minh Đạo*, 6A4, THCS Nguyễn Du, *Trần Quang Khôi*, 6A5, THCS Chu Văn An, TP. Thái Nguyên; **Thanh Hóa:** *Nguyễn Viết Quang Anh*, 7H, THCS Trần Mai Ninh, TP. Thanh Hóa, *Nguyễn Hoàng Long*, 7B, *Lê Phú Quang*, 7D, THCS Nhữ Bá Sỹ, Bút Sơn, Hoằng Hóa; **Vĩnh Phúc:** *Tạ Khắc Hưng, Nguyễn Duy Thành, Hoàng Minh Hiếu, Nguyễn Huy Hoàng Sơn, Nguyễn Minh Huy, Phùng Thu Thủy, Nguyễn Minh Quân*, 6A2 THCS Yên Lạc, Yên Lạc.

*VŨ ĐÌNH HÒA*

---

**Bài T3/512.** *Giải hệ phương trình*

$$\begin{cases} x^2 = 2z - 1 \\ y^2 = xz \\ z^2 = 2y - 1 \end{cases}.$$

*Lời giải.* Hệ phương trình tương đương với

$$\begin{cases} x^2 - 2z + 1 = 0 \\ 2y^2 - 2xz = 0 \\ 2z^2 - 4y + 2 = 0 \end{cases}.$$

Cộng theo vế các phương trình, ta được:

$$(x^2 - 2xz + z^2) + 2(y^2 - 2y + 1) + (z^2 - 2z + 1) = 0$$
$$\Leftrightarrow (x - z)^2 + 2(y - 1)^2 + (z - 1)^2 = 0 \Leftrightarrow x = y = z = 1.$$

Thử lại, $x = y = z = 1$ thỏa mãn hệ phương trình trong đầu bài. Vậy hệ có nghiệm duy nhất là $(x, y, z) = (1, 1, 1)$.

*Nhận xét.* Có thể giải bài toán bằng cách khác như sau: Từ các phương trình $\begin{cases} x^2 = 2z - 1 \\ z^2 = 2y - 1 \end{cases} \Rightarrow z \ge \dfrac{1}{2}, y \ge \dfrac{1}{2}$; kết hợp với PT thứ hai $y^2 = xz \Rightarrow x > 0$.

Ta có: $2z = x^2 + 1 \ge 2x \Rightarrow z \ge x$; $2y = z^2 + 1 \ge 2z \Rightarrow y \ge z$, suy ra $y \ge z \ge x > 0 \Rightarrow y^2 \ge xz$. Dấu đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$. Do đó phương trình thứ hai trong hệ: $y^2 = xz \Leftrightarrow x = y = z = 1$: thỏa mãn hệ phương trình.

Một số bạn giải cách này nhưng không chứng minh $x, y, z$ là các số dương nên từ $y \ge z \ge x$ suy ra $y^2 \ge xz$ là không chặt chẽ. Các bạn sau đây có bài giải tốt: **Quảng Trị:** *Nguyễn Anh Quân*, 8D, THCS Trần Hưng Đạo, Cam Lộ; **Hà Tĩnh:** *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân; **Nghệ An:** *Hồ Phương Lê*, 7A, THCS Hồ Xuân Hương, Quỳnh Lưu; **Hà Nội:** *Lê Ngọc Tùng*, 9A, THCS Nguyễn Trực, Thanh Oai; **Hưng Yên:** *Lê Tuấn Nghĩa*, 7C, THCS Đoàn Thị Điểm, Yên Mỹ.

*NGUYỄN ANH DŨNG*

---

**Bài T4/512.** *Cho tam giác nhọn $ABC$, kẻ các đường cao $CH, BK$ ($H, K$ lần lượt nằm trên $AB$ và $AC$). Trên tia $CH$ lấy điểm $P$, trên tia $BK$ lấy điểm $Q$ sao cho góc $\widehat{PAQ} = 90^\circ$. Kẻ $AM$ vuông góc với $PQ$ ($M$ nằm trên $PQ$). Chứng minh rằng $MB$ vuông góc với $MC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/fig-08-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/512">
</figure>

*Lời giải.* Ta có:
- $\widehat{AMP} = \widehat{AHP} = 90^\circ$ nên tứ giác $AMHP$ là tứ giác nội tiếp, suy ra $\widehat{MHC} = \widehat{MAP}$ (1).
- $\widehat{AMQ} = \widehat{AKQ} = 90^\circ$ nên tứ giác $AMKQ$ là tứ giác nội tiếp, suy ra $\widehat{MKA} = \widehat{MQA}$ (2).

Mặt khác, tam giác $APQ$ vuông tại $A$, có $AM$ là đường cao nên $\widehat{MAP} = \widehat{AQM}$ (3).

Từ (1), (2) và (3) suy ra $\widehat{MHC} = \widehat{MKA}$, nên đến tứ giác $HMKC$ là tứ giác nội tiếp.

Lại có, $\widehat{BHC} = \widehat{BKC} = 90^\circ$ nên tứ giác $BCKH$ là tứ giác nội tiếp. Vậy $B, C, K, M, H$ thuộc đường tròn đường kính $BC$.

Do đó $\widehat{BMC} = 90^\circ$, hay $BM \perp CM$.

*Nhận xét.* 1) Có thể chứng minh $\triangle AMC \sim \triangle QMB$, từ đó suy ra $BM \perp CM$.

2) Các bạn sau đây có lời giải tốt: **Phú Thọ:** *Nguyễn Phạm Thanh Nga*, 9A3, THCS Lâm Thao; **Hà Nội:** *Nguyễn Đức Minh*, 8A, THPT chuyên Hà Nội – Amsterdam; *Lê Ngọc Tùng*, 9A, THCS Nguyễn Trực, Thanh Oai; **Sóc Trăng:** *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách; **Nghệ An:** *Phạm Trung Kiên*, 9A1, THCS Nghi Hương, Cửa Lò; **Quảng Trị:** *Nguyễn Anh Quân*, 8D, THCS Trần Hưng Đạo, Cam Lộ.

*NGUYỄN THANH HỒNG*

---

**Bài T5/512.** *Cho ba số dương $a, b, c$ thỏa mãn $ab + bc + ca = 8$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = 3(a^2 + b^2 + c^2) + \frac{27(a + b)(b + c)(c + a)}{(a + b + c)^3}.$$

*Lời giải.* Tất cả các bất đẳng thức được dùng trong bài toán này là bất đẳng thức Cauchy cho hai số thực dương. Ta có:
- $(a + b + c)(ab + bc + ca) = (a + b)(b + c)(c + a) + abc$

$$= (a + b)(b + c)(c + a) + \sqrt{ab} \cdot \sqrt{bc} \cdot \sqrt{ca} \le (a + b)(b + c)(c + a) + \frac{a + b}{2} \cdot \frac{b + c}{2} \cdot \frac{c + a}{2} = \frac{9}{8}(a + b)(b + c)(c + a)$$

$$\Rightarrow 9(a + b)(b + c)(c + a) \ge 8(a + b + c)(ab + bc + ca) = 64(a + b + c).$$

- $3(a^2 + b^2 + c^2) = a^2 + b^2 + c^2 + (a^2 + b^2) + (b^2 + c^2) + (c^2 + a^2) \ge a^2 + b^2 + c^2 + 2ab + 2bc + 2ca = (a + b + c)^2$

$$= \frac{a^2 + b^2}{2} + \frac{b^2 + c^2}{2} + \frac{c^2 + a^2}{2} + 2(ab + bc + ca) \ge 3(ab + bc + ca) = 24.$$

Sử dụng các bất đẳng thức trên ta nhận được:

$$P = 3(a^2 + b^2 + c^2) + \frac{27(a + b)(b + c)(c + a)}{(a + b + c)^3} \ge 3(a^2 + b^2 + c^2) + \frac{3 \cdot 64(a + b + c)}{(a + b + c)^3}$$

$$\ge (a^2 + b^2 + c^2) + 16 + \frac{192}{3(a^2 + b^2 + c^2)} = (a^2 + b^2 + c^2) + \frac{64}{a^2 + b^2 + c^2} + 16$$

$$\ge 2\sqrt{(a^2 + b^2 + c^2) \cdot \frac{64}{a^2 + b^2 + c^2}} + 16 = 2 \cdot 8 + 16 = 32.$$

$P = 32 \Leftrightarrow a = b = c = \dfrac{2\sqrt{6}}{3}$. Vậy $\min P = 32$.

*Nhận xét.* Đây là bài toán bất đẳng thức dạng cơ bản, không quá khó, các bạn học sinh sau có lời giải đúng: **Phú Thọ:** *Phùng Đăng Dương, Lương Minh Hiếu*, 9C, THCS Văn Lang, TP. Việt Trì; **Vĩnh Phúc:** *Tạ Kim Nam Tuấn*, 8A2, THCS Yên Lạc, Yên Lạc; **Hà Nội:** *Lê Ngọc Tùng*, 9A, THCS Nguyễn Trực, Thanh Oai; **Hải Phòng:** *Trần Trung Phúc*, 8A4, THCS Ngô Gia Tự, Hồng Bàng; **Thanh Hóa:** *Nguyễn Viết Quang Anh*, 7H, THCS Trần Mai Ninh, TP. Thanh Hóa; **Nghệ An:** *Nguyễn Công An*, 8C, *Phạm Văn Quyền*, 9A, THCS Lý Nhật Quang, Đô Lương, *Phạm Ngọc Trinh*, 9B, THCS Hồ Xuân Hương, Quỳnh Lưu; **Quảng Trị:** *Nguyễn Anh Quân*, 8D, THCS Trần Hưng Đạo, Cam Lộ; **Sóc Trăng:** *Nguyễn Anh Thư*, 7A1, THCS Kế An, *Lê Hồ Trọng Tín*, 8A8, THCS Kế Sách, Kế Sách; **Cần Thơ:** *Nguyễn Duy Khang*, 8A5, THCS An Hòa, *Liên Trần Huy Hoàng*, 8A3, THCS Lương Thế Vinh, *Thân Kiều Trang*, 9A3, THCS An Khánh, Ninh Kiều, *Nguyễn Phan Minh Tiến*, 8A2, THCS An Thới, Bình Thủy.

*NGUYỄN MINH ĐỨC*

---

**Bài T6/512.** *Cho ba số thực dương $x, y, z$ thỏa mãn $x \ge z$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{xz}{y^2 + yz} + \frac{y^2}{xz + yz} + \frac{x + 2z}{x + z}.$$

*Lời giải.* Với $x, y, z$ là các số thực dương nên $P$ được viết thành

$$P = \frac{\dfrac{x}{y}}{1 + \dfrac{y}{z}} + \frac{\dfrac{y}{z}}{1 + \dfrac{x}{y}} + \frac{1}{1 + \dfrac{x}{z}} + 1.$$

Đặt $\dfrac{x}{y} = a; \dfrac{y}{z} = b$ ($a, b > 0$) thì $\dfrac{x}{z} = ab$ và $ab \ge 1$. Khi đó

$$P = \frac{a}{1 + b} + \frac{b}{1 + a} + \frac{1}{1 + ab} + 1 = \left(\frac{a}{1 + b} + 1\right) + \left(\frac{b}{1 + a} + 1\right) + \frac{1}{1 + ab} - 1 = (a + b + 1)\left(\frac{1}{1 + a} + \frac{1}{1 + b}\right) + \frac{1}{1 + ab} - 1.$$

Từ BĐT $(X - Y)^2 \ge 0$ và với $X > 0, Y > 0$ dễ dàng suy ra hai BĐT sau:

$$\frac{1}{X} + \frac{1}{Y} \ge \frac{4}{X + Y} \quad (*); \qquad XY \le \frac{(X + Y)^2}{4} \quad (**)$$

dấu bằng xảy ra khi $X = Y$.

Áp dụng BĐT (*) và (**) ta có:

$$P \ge (a + b + 1) \cdot \frac{4}{a + b + 2} + \frac{1}{1 + \dfrac{(a + b)^2}{4}} - 1 = \frac{4(t + 1)}{t + 2} + \frac{4}{t^2 + 4} - 1 \quad (1),$$

trong đó $t = a + b$ và $t \ge 2\sqrt{ab} = 2\sqrt{\dfrac{x}{z}} \ge 2$ (vì $x \ge z$).

*Cách 1.* Nhận thấy

$$\frac{4(t + 1)}{t + 2} + \frac{4}{t^2 + 4} - \frac{7}{2} = \frac{(t - 2)^3}{2(t + 2)(t^2 + 4)} \ge 0$$

nên $\dfrac{4(t + 1)}{t + 2} + \dfrac{4}{t^2 + 4} \ge \dfrac{7}{2} \quad (2)$.

Từ (1) và (2) suy ra $P \ge \dfrac{5}{2}$. Đẳng thức xảy ra khi $t = 2$ và $a = b$, suy ra $a = b = 1$ tức là $x = y = z$. Vậy $\min P = \dfrac{5}{2}$.

*Cách 2.* Xét hàm số $f(t) = \dfrac{t + 1}{t + 2} + \dfrac{1}{t^2 + 4}$ với $t \ge 2$. Ta có:

$$f'(t) = \frac{1}{(t + 2)^2} - \frac{2t}{(t^2 + 4)^2} = \frac{(t - 2)^2(t^2 + 2t + 4)}{(t + 2)^2(t^2 + 4)^2} \ge 0$$

với mọi $t \ge 2$ nên $f(t)$ đồng biến trên $[2; +\infty)$. Vì vậy $f(t) \ge f(2) = \dfrac{7}{8}$ nên $P \ge 4 \cdot \dfrac{7}{8} - 1 = \dfrac{5}{2}$; $P = \dfrac{5}{2} \Leftrightarrow t = 2$. Vậy $\min P = \dfrac{5}{2}$.

*Nhận xét.* 1) Rất nhiều bạn tham gia giải bài và đều theo một trong hai cách trên. Tuy nhiên, có trường hợp các bài có bài giải giống nhau thì không được tính điểm.

2) Tuyên dương các bạn sau có lời giải tốt: **Hà Nội:** *Nguyễn Xuân Tùng*, 10 Toán, THPT chuyên KHTN, ĐHQG Hà Nội; **Quảng Trị:** *Nguyễn Anh Quân*, 8D, THCS Trần Hưng Đạo, Cam Lộ; *Nguyễn Hữu Hoàng Long*, 10 Toán, THPT chuyên Lê Quý Đôn; **Sóc Trăng:** *Nguyễn Đức Thọ*, 10A1T, Lâm Khánh Hòa, 11A2T, THPT chuyên Nguyễn Thị Minh Khai; **Cần Thơ:** *Trần Kiều Trang*, 9A3, THCS An Khánh, Ninh Kiều, *Phan Trung Đức*, 11 A1, THPT chuyên Lý Tự Trọng; **Quảng Bình:** *Lê Đức Hạnh, Lê Hồng Anh*, 10 Toán 2, THPT chuyên Võ Nguyên Giáp; **Đồng Tháp:** *Nguyễn Thiên Lý*, 10T1, THPT Nguyễn Quang Diêu, Cao Lãnh; **Bạc Liêu:** *Đỗ Văn Dương*, 12CA, THPT Trần Văn Bảy, Phước Long; **Hà Tĩnh:** *Lê Phan Việt Cường*, 10T1, THPT chuyên Hà Tĩnh; **Bình Định:** *Nguyễn Huy Hoàng*, 10T, THPT chuyên Lê Quý Đôn.

*PHẠM THỊ BẠCH NGỌC*

---

**Bài T7/512.** *Tìm nghiệm nguyên dương của*

$$\tan\frac{3\pi}{x} + 4\sin\frac{2\pi}{x} = \sqrt{x}. \quad (1)$$

*Lời giải.* (Của bạn *Ngô Văn Minh Thắng*, 12 Toán 1, THPT chuyên Nguyễn Huệ, **Hà Nội**) Ta có:

$$(1) \Leftrightarrow \left(\tan\frac{3\pi}{x} + 4\sin\frac{2\pi}{x}\right)^2 = x, \; x > 0 \Leftrightarrow \left(\sin\frac{3\pi}{x} + 4\cos\frac{3\pi}{x}\sin\frac{2\pi}{x}\right)^2 = x\cos^2\frac{3\pi}{x} \quad (2).$$

Để cho gọn, đặt $\dfrac{\pi}{x} = t$. Ta có:

$$2\text{VT}(2) = 2(\sin^2 3t + 8\sin 3t \cos 3t \sin 2t + 16\cos^2 3t \sin^2 2t)$$
$$= (1 - \cos 6t) + 8\sin 6t \sin 2t + 8(1 + \cos 6t)(1 - \cos 4t)$$
$$= (1 - \cos 6t) + 4(\cos 4t - \cos 8t) + 8(1 + \cos 6t)(1 - \cos 4t)$$
$$= 9 - 4\cos 4t + 7\cos 6t - 4\cos 8t - 8\cos 6t \cos 4t$$
$$= 9 - 4\cos 4t + 7\cos 6t - 4\cos 8t - 4(\cos 10t + \cos 2t)$$
$$= 9 + 11\cos 6t - 4(\cos 2t + \cos 4t + \cos 6t + \cos 8t + \cos 10t).$$

Ta có:

$$\cos 2t + \cos 4t + \cos 6t + \cos 8t + \cos 10t = \frac{1}{2\sin t}(2\sin t \cos 2t + 2\sin t \cos 4t + 2\sin t \cos 6t + 2\sin t \cos 8t + 2\sin t \cos 10t)$$
$$= \frac{1}{2\sin t}(\sin 3t - \sin t + \sin 5t - \sin 3t + \sin 7t - \sin 5t + \sin 9t - \sin 7t + \sin 11t - \sin 9t)$$
$$= \frac{1}{2\sin t}(\sin 11t - \sin t) = \frac{\sin 11t}{2\sin t} - \frac{1}{2}.$$

Vậy

$$(2) \Leftrightarrow 9 + 11\cos 6t - 2\frac{\sin 11t}{\sin t} + 2 = x(1 + \cos 6t) \Leftrightarrow (11 - x)\cos^2\frac{3\pi}{x} = \frac{\sin\dfrac{11\pi}{x}}{\sin\dfrac{\pi}{x}} \quad (3).$$

*Nhận xét:* $x = 11$ là nghiệm của (3).

Xét hàm số $f(x) = \tan\dfrac{3\pi}{x} + 4\sin\dfrac{2\pi}{x} - \sqrt{x}$.

Để $\tan\dfrac{3\pi}{x}$ có nghĩa thì $\dfrac{3\pi}{x} \ne \dfrac{\pi}{2} + k\pi \; (k \in \mathbb{Z}) \Leftrightarrow x \ne 2; 6$ (do $x \in \mathbb{N}^+$).

Xét các trường hợp:
1) $x = 1$: $\text{VT}(1) = \tan 3\pi + 4\sin 2\pi = 0 < \sqrt{1} = \text{VP}(1)$.
2) $x = 3$: $\text{VT}(1) = \tan\pi + 4\sin\dfrac{2\pi}{3} = 2\sqrt{3} > \sqrt{3} = \text{VP}(1)$.

Vậy (1) không có nghiệm nguyên $0 < x \le 3$.

Nếu $x \ge 4$ thì $0 < \dfrac{1}{x} \le \dfrac{1}{4}$. Suy ra $0 < \dfrac{2\pi}{x} \le \dfrac{\pi}{2}$. Do đó $\cos\dfrac{2\pi}{x} > 0$. Vậy với $x \ge 4$ ta có:

$$f'(x) = -\frac{3\pi}{x^2\cos^2\dfrac{3\pi}{x}} - \frac{8\pi}{x^2}\cos\frac{2\pi}{x} - \frac{1}{2\sqrt{x}} < 0.$$

Hàm số $y = f(x)$ nghịch biến chặt khi $x \ge 4$. Chứng tỏ phương trình $f(x) = 0$ có duy nhất nghiệm $x = 11$.

*Nhận xét.* 1) Chứng minh đẳng thức $\tan\dfrac{3\pi}{11} + 4\sin\dfrac{2\pi}{11} = \sqrt{11}$ và nhiều đẳng thức thú vị khác có thể xem trong [1] Victor H. Moll, *An elementary trigonometry equation*, The College Mathematics Journal, Vol. 39, No. 5 (Nov., 2008), pp. 395–399.

2) Ngoài bạn *Thắng*, các bạn sau đây có lời giải đúng: **Bình Định:** *Nguyễn Huy Hoàng*, 10T, THPT chuyên Lê Quý Đôn; **Hưng Yên:** *Cao Trung Hiếu*, 11A1, THPT Dương Quảng Hàm, Văn Giang.

*TẠ DUY PHƯỢNG*

---

**Bài T8/512.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, ngoại tiếp đường tròn $(I)$. Gọi $M$ là trung điểm cạnh $BC$, $X$ là điểm chính giữa cung $\wideparen{BAC}$ của đường tròn $(O)$, $P, Q$ lần lượt là hình chiếu vuông góc của $M$ trên $CI, BI$. Chứng minh rằng $XI \perp PQ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/fig-08-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/512">
</figure>

*Lời giải.* Gọi $H, K$ theo thứ tự là hình chiếu của $X$ trên $BI, CI$. Ta có $\widehat{MKC} = \widehat{MXC} = \dfrac{1}{2}\widehat{BAC}$ (1).

Mặt khác $\widehat{KIB} = \widehat{IBC} + \widehat{ICB} = \dfrac{1}{2}(\widehat{ABC} + \widehat{ACB}) = 90^\circ - \dfrac{1}{2}\widehat{BAC}$ (2).

Từ (1) và (2) suy ra: $\widehat{MKC} + \widehat{KIB} = 90^\circ \Rightarrow BI \perp MK$, mà $BI \perp MQ$ nên ba điểm $M, Q, K$ thẳng hàng. Chứng minh tương tự có ba điểm $M, P, H$ thẳng hàng.

Khi đó $\widehat{KPQ} = \widehat{KHQ} = \widehat{KHI} = \widehat{KXI}$ (do các tứ giác $PQKH, XKIH$ là tứ giác nội tiếp). Từ đó dễ suy ra $XI \perp PQ$.

*Nhận xét.* Cũng có thể giải bài toán này theo hướng: Gọi $D, E$ lần lượt là giao điểm của $BI$ với $AC$, $CI$ với $AB$. Chỉ ra $PQ \parallel DE$, sau đó chứng tỏ rằng $XI$ là đường trung trực của đoạn thẳng $DE$. Các bạn sau có lời giải gọn hơn cả: **Vĩnh Phúc:** *Trần Ánh Dương*, 10A1, THPT chuyên Vĩnh Phúc; **Bắc Ninh:** *Nguyễn Tất Đạt*, 10A1, THPT Yên Phong số 1, Yên Phong; **Hà Tĩnh:** *Nguyễn Thị Hà Chi*, 10 Toán 1, THPT chuyên Hà Tĩnh, TP. Hà Tĩnh; **Quảng Bình:** *Đặng Hoàng Duy*, 10 Toán 1, THPT chuyên Võ Nguyên Giáp, TP. Đồng Hới; **Quảng Trị:** *Nguyễn Anh Quân*, 8D, THCS Trần Hưng Đạo, Cam Lộ, *Nguyễn Hữu Hoàng Long, Ngô Hoàng Thành Đạt*, 10 Toán, THPT chuyên Lê Quý Đôn, TP. Đông Hà; **Đồng Tháp:** *Nguyễn Trúc Như Bình*, 11T, THPT chuyên Nguyễn Quang Diệu; **Bình Định:** *Nguyễn Huy Hoàng*, 10T, THPT chuyên Lê Quý Đôn; **Phú Yên:** *Nguyễn Thanh Phúc*, 11 Toán 1, THPT chuyên Lương Văn Chánh; **Sóc Trăng:** *Lâm Khánh Hòa*, 11A2T, THPT chuyên Nguyễn Thị Minh Khai; **Cần Thơ:** *Phan Trung Đức*, 11A1, THPT chuyên Lý Tự Trọng, TP. Cần Thơ; **TP. Hồ Chí Minh:** *Nguyễn Phúc Thịnh*, 11CT1, THPT chuyên Lê Hồng Phong.

*HỒ QUANG VINH*

---

**Bài T9/512.** *Cho tam giác $ABC$ có diện tích $S$ và các cạnh $BC = a, CA = b, AB = c$. Giải hệ phương trình*

$$\begin{cases} a^2 x + b^2 y + c^2 z = 4S & (1) \\ xy + yz + zx = 1 & (2) \end{cases}.$$

*Lời giải.* (Theo đa số các bạn)

Từ (2) ta có: $z(x + y) = 1 - xy$, suy ra $x + y \ne 0$.

Viết lại hệ dưới dạng $\begin{cases} z = \dfrac{4S - a^2 x - b^2 y}{c^2} & (3) \\ z = \dfrac{1 - xy}{x + y} & (4) \end{cases}$.

Từ (3) và (4) suy ra: $\dfrac{4S - a^2 x - b^2 y}{c^2} = \dfrac{1 - xy}{x + y}$

$$\Leftrightarrow (4S - a^2 x - b^2 y)(x + y) = c^2(1 - xy)$$
$$\Leftrightarrow a^2 x^2 + [(a^2 + b^2 - c^2)y - 4S]x + b^2 y^2 - 4Sy + c^2 = 0 \quad (5).$$

Sử dụng công thức $a^2 + b^2 - c^2 = 2ab\cos C = \cot C \times 2ab\sin C = 4S\cot C$ ta xét (5) dưới dạng phương trình bậc hai theo $x$:

$$a^2 x^2 + 4S(y\cot C - 1)x + b^2 y^2 - 4Sy + c^2 = 0 \quad (6)$$

có nghiệm nên

$$\Delta' = 4S^2(y\cot C - 1)^2 - a^2(b^2 y^2 - 4Sy + c^2) \ge 0$$
$$\Leftrightarrow (a^2 b^2 - 4S^2\cot^2 C)y^2 + (8S^2\cot C - 4a^2 S)y + a^2 c^2 - 4S^2 \le 0 \quad (7).$$

Theo định lý hàm số sin và côsin, thì

$$a^2 b^2 - 4S^2\cot^2 C = \frac{4S^2}{\sin^2 C} - 4S^2\cot^2 C = 4S^2,$$
$$a^2 c^2 - 4S^2 = \frac{4S^2}{\sin^2 B} - 4S^2 = 4S^2\cot^2 B,$$
$$8S^2\cot C - 4a^2 S = 4S(2S\cot C - a^2) = 4S\left(\frac{a^2 + b^2 - c^2}{2} - a^2\right) = -2S(c^2 + a^2 - b^2) = -8S^2\cot B.$$

Thế các giá trị trên vào (7) ta thu được:

$$4S^2 y^2 - 8S^2\cot B \cdot y + 4S^2\cot^2 B \le 0 \Leftrightarrow 4S^2(y - \cot B)^2 \le 0.$$

Suy ra $y = \cot B$. Hoán vị vai trò $x, y, z$, ta thu được $x = \cot A$ và $z = \cot C$.

Thử lại, ta thấy nghiệm $(x, y, z) = (\cot A, \cot B, \cot C)$ thỏa mãn.

*Kết luận.* Bài toán có nghiệm duy nhất $(x, y, z) = (\cot A, \cot B, \cot C)$.

*Nhận xét.* Có nhiều lời giải gửi đến tòa soạn đã sử dụng các BĐT cổ điển AM-GM (BĐT Cauchy) và BĐT Schwarz. Tuy nhiên, các bạn chưa xét chi tiết điều kiện tương ứng để dấu đẳng thức xảy ra nên kết luận nghiệm $(x, y, z) = \left(\dfrac{1}{\sqrt{3}}, \dfrac{1}{\sqrt{3}}, \dfrac{1}{\sqrt{3}}\right)$ là không đúng. Các bạn sau đây có lời giải đúng: *Đặng Duy Hậu*, 11A1, THPT Dương Quảng Hàm, **Hưng Yên**; *Ngô Quốc Bảo*, 10/9, THPT Nguyễn Đình Chiểu, **Bến Tre**.

*NGUYỄN VĂN MẬU*

---

**Bài T10/512.** *Chứng minh rằng với mọi số nguyên dương $n$ thì ta luôn có $n$ và $2^{2^n} + 1$ là hai số nguyên tố cùng nhau.*

*Lời giải.* (Theo bạn *Nguyễn Thanh Phúc*, 11 Toán 1, THPT chuyên Lương Văn Chánh, **Phú Yên**).

Trước hết ta chứng minh nhận xét sau: *Cho $p$ là số nguyên tố. Nếu $p \mid 2^{2^n} + 1$ thì $p \equiv 1 \pmod{2^{n+1}}$.*

Thật vậy $p \mid 2^{2^n} + 1$ suy ra $p$ lẻ. Ta có:

$$2^{2^n} + 1 \equiv 0 \pmod{p} \Rightarrow 2^{2^n} \equiv -1 \pmod{p} \Rightarrow 2^{2^{n+1}} \equiv 1 \pmod{p}.$$

Gọi $h = \text{ord}_p(2)$ ta có: $h \mid 2^{n+1} \Rightarrow h = 2^s \; (s \le n + 1)$.

Giả sử $s < n + 1 \Rightarrow h \mid 2^n \Rightarrow 2^{2^n} \equiv 1 \pmod{p}$. Mà $2^{2^n} \equiv -1 \pmod{p} \Rightarrow 2 \equiv 0 \pmod{p} \Rightarrow p = 2$, mâu thuẫn. Vậy $s = n + 1$ tức là $h = 2^{n+1}$. Lại có theo định lý Fermat nhỏ thì $2^{p-1} \equiv 1 \pmod{p}$. Suy ra $h \mid p - 1 \Rightarrow p \equiv 1 \pmod{h} \Leftrightarrow p \equiv 1 \pmod{2^{n+1}}$.

Trở lại bài toán, giả sử $p \mid 2^{2^n} + 1$. Theo nhận xét trên $p \equiv 1 \pmod{2^{n+1}}$ nên $p = 2^{n+1} k + 1 \; (k \in \mathbb{N}^*)$.

Do đó $p = 2^{n+1} k + 1 > 2^{n+1} > (1 + 1)^n \ge 1 + n > n$. Vậy $p$ không là ước của $n$. Bài toán được giải xong.

*Nhận xét.* Các bạn tham gia giải đều có lời giải đúng với các cách giải khác nhau. Các bạn sau có lời giải tốt: **Vĩnh Phúc:** *Trần Ánh Dương*, 10A1, THPT chuyên Vĩnh Phúc; **Hà Tĩnh:** *Phan Thành Tín, Lưu Ngân Hà*, 10 Toán 1, THPT chuyên Hà Tĩnh, TP. Hà Tĩnh; **Quảng Bình:** *Đặng Hoàng Duy*, 10 Toán 1, THPT chuyên Võ Nguyên Giáp, TP. Đồng Hới; **Thừa Thiên Huế:** *Nguyễn Duy Phước*, 11 Toán 1, THPT chuyên Quốc Học Huế, TP. Huế; **Bà Rịa – Vũng Tàu:** *Phan Trung Kiên*, 10T1, THPT chuyên Lê Quý Đôn, TP. Vũng Tàu.

*ĐẶNG HÙNG THẮNG*

---

**Bài T11/512.** *Cho các dãy số $(x_n), (y_n)$ được xác định bởi $x_1 = 3, x_2 = 17, y_1 = 4, y_2 = 24$, $x_{n+2} = 6x_{n+1} - x_n; y_{n+2} = 6y_{n+1} - y_n \; (n \ge 1)$. Chứng minh rằng không có số hạng nào của các dãy số $(x_n), (y_n)$ là lập phương của một số nguyên.*

*Lời giải.*

*Cách 1.* Bằng phương pháp quy nạp ta chứng minh được: $x_n, y_n$ là các số nguyên, $x_n$ là số lẻ, $x_{n+1} > x_n \ge 3, y_{n+1} > y_n \ge 4, \forall n \in \mathbb{N}^*$. Cũng bằng phương pháp quy nạp ta chứng minh được:

$$x_{n+1} = 3x_n + 2y_n, \quad y_{n+1} = 4x_n + 3y_n, \quad \forall n \in \mathbb{N}^*.$$

Suy ra: $2x_{n+1}^2 - y_{n+1}^2 = 2x_n^2 - y_n^2, \forall n \in \mathbb{N}^*$. Do đó $2x_n^2 - y_n^2 = 2, \forall n \in \mathbb{N}^*$.

- Giả sử tồn tại số nguyên dương $n$ và số nguyên $a$ sao cho $y_n = a^3$. Suy ra $a \ge 2$ và $2x_n^2 - a^6 = 2$. Do đó $a$ là số chẵn. Suy ra tồn tại số nguyên $b$ sao cho $a = 2b$. Từ đó:

$$x_n^2 - 32b^6 = 1 \Rightarrow (x_n - 1)(x_n + 1) = 32b^6.$$

Ta có: $(x_n - 1, x_n + 1) = 2$.

TH1: Tồn tại các số nguyên dương $c, d$ sao cho: $x_n - 1 = 2c^6, x_n + 1 = 16d^6 \Rightarrow 16d^6 - 2c^6 = 2 \Rightarrow 8d^6 - c^6 = 1 \Rightarrow (2d^2 - c^2)(4d^4 + 2c^2 d^2 + c^4) = 1$, đây là điều vô lý.

TH2: Tồn tại các số nguyên dương $c, d$ sao cho: $x_n - 1 = 16c^6, x_n + 1 = 2d^6 \Rightarrow 2d^6 - 16c^6 = 2 \Rightarrow d^6 - 8c^6 = 1 \Rightarrow (d^2 - 2c^2)(d^4 + 2c^2 d^2 + 4c^4) = 1$, đây là điều vô lý. Vậy không có số hạng nào của dãy số $(y_n)$ là lập phương của một số nguyên.

- Giả sử tồn tại số nguyên dương $m$ và số nguyên $k$ sao cho $x_m = k^3 \Rightarrow k \ge 2$ và $k$ là số lẻ. Do đó $2k^6 - 2 = y_m^2$. Suy ra $y_m$ là số chẵn, vậy tồn tại số nguyên $h$ sao cho $y_m = 2h$. Vì $y_m \ge 4$ nên $h \ge 2$. Ta có: $2k^6 - 2 = y_m^2 = 4h^2 \Leftrightarrow k^6 - 1 = 2h^2 \Leftrightarrow (k^2 - 1)(k^4 + k^2 + 1) = 2h^2$.

Gọi $t$ là ước chung lớn nhất của $k^2 - 1$ và $k^4 + k^2 + 1$ thì $t = 1$ hoặc $t = 3$.

TH1: $t = 1$. Khi đó tồn tại các số nguyên dương $p, q$ sao cho $k^2 - 1 = 2p^2, k^4 + k^2 + 1 = q^2$ hoặc tồn tại các số nguyên dương $p, q$ sao cho $k^2 - 1 = p^2, k^4 + k^2 + 1 = 2q^2$.
Nếu $k^2 - 1 = p^2$ thì $(k + p)(k - p) = 1$, vô lý.
Nếu $k^4 + k^2 + 1 = q^2$ thì $(k^2 + k + 1)(k^2 - k + 1) = q^2$. Vì $k^2 + k + 1$ và $k^2 - k + 1$ nguyên tố cùng nhau nên tồn tại các số nguyên dương $r, s$ sao cho $k^2 + k + 1 = r^2, k^2 - k + 1 = s^2$. Suy ra $3 = (2k + 1 + 2r)(2r - 2k - 1)$ (vô lý).

TH2: $t = 3$. Khi đó tồn tại các số nguyên dương $p, q$ sao cho $k^2 - 1 = 6p^2, k^4 + k^2 + 1 = 3q^2$. Suy ra $(k^2 + k + 1)(k^2 - k + 1) = 3q^2$. Vì $k^2 + k + 1$ và $k^2 - k + 1$ nguyên tố cùng nhau nên tồn tại các số nguyên dương $r, s$ sao cho $k^2 - k + 1 = 3r^2, k^2 + k + 1 = s^2$ hoặc tồn tại các số nguyên dương $r, s$ sao cho $k^2 - k + 1 = r^2, k^2 + k + 1 = 3s^2$.
Nếu $k^2 + k + 1 = s^2$ thì $(2s + 2k + 1)(2s - 2k - 1) = 3$, vô lý.
Nếu $k^2 - k + 1 = r^2$ thì $(2r + 2k - 1)(2r - 2k + 1) = 3$, vô lý.

Vậy không có số hạng nào của dãy số $(x_n)$ là lập phương của một số nguyên.

*Kết luận:* Không có số hạng nào của các dãy số $(x_n), (y_n)$ là lập phương của một số nguyên.

*Cách 2.* Xét dãy số $(x_n)$, ta có:

$$x_{n+2} = 6x_{n+1} - x_n \Leftrightarrow \frac{x_{n+2} + x_n}{x_{n+1}} = 6 \Rightarrow \frac{x_{n+2} + x_n}{x_{n+1}} = \frac{x_{n+1} + x_{n-1}}{x_n}$$
$$\Rightarrow x_{n+2} x_n - x_{n+1}^2 = x_{n+1} x_{n-1} - x_n^2 = \dots = x_3 x_1 - x_2^2 = 8.$$

Thay $x_{n+2} = 6x_{n+1} - x_n$ vào kết quả trên ta được:

$$(6x_{n+1} - x_n)x_n - x_{n+1}^2 = 8 \Leftrightarrow x_{n+1}^2 - 6x_n x_{n+1} + x_n^2 + 8 = 0 \quad (1).$$

Rõ ràng $(x_n)$ là dãy số nguyên với mọi $n \ge 1$ nên PT (1) ẩn $x_{n+1}$ phải có nghiệm nguyên hay biệt số $\Delta'$ phải là số chính phương, tức là:

$$\Delta' = 9x_n^2 - (x_n^2 + 8) = k^2 \quad (1'), \; k \in \mathbb{Z}^+.$$

Ta thấy $\text{VT}(1') \vdots 8 \Rightarrow k^2 \vdots 8 \Rightarrow k \vdots 4$. Đặt $k = 4l$ với $l$ nguyên dương $\Rightarrow x_n^2 - 1 = 2l^2 \quad (2), \; l \in \mathbb{Z}^+, n \ge 1$.

Giả sử ngược lại, tồn tại $x_c = a^3 \; (c = 1, \dots, n)$ với $a$ là số nguyên dương. Thay vào (2) ta có:

$$a^6 - 1 = 2l^2 \quad (3), \; a, l \in \mathbb{Z}^+.$$

Bây giờ ta chỉ cần chứng minh (3) không có nghiệm nguyên. Dễ thấy với $l = 1$ (3) không có nghiệm nguyên. Xét $l \ge 2$. Ta có:

$$a^6 - 1 = 2l^2 \Leftrightarrow (a^3 - 1)(a^3 + 1) = 2l^2.$$

Có các trường hợp: $\begin{cases} a^3 - 1 = 1 \\ a^3 + 1 = 2l^2 \end{cases}, \begin{cases} a^3 - 1 = 2 \\ a^3 + 1 = l^2 \end{cases}, \begin{cases} a^3 - 1 = l \\ a^3 + 1 = 2l \end{cases}$. Ta thấy các hệ trên không có nghiệm nguyên dương $(a, l)$. Vậy mọi số hạng của dãy $(x_n)$ không là lập phương của một số nguyên.

Làm tương tự, ta cũng thấy mọi số hạng của dãy $(y_n)$ cũng không là lập phương của một số nguyên.

*Nhận xét.* Đây là bài toán hay và khó. Chỉ có duy nhất bạn *Lâm Khánh Hòa*, 11A2T, THPT chuyên Nguyễn Thị Minh Khai, **Sóc Trăng** có lời giải đúng. Lời giải ở cách 1 là của bạn *Trần Xuân Đáng*, tác giả đề toán và ở cách 2 là của bạn *Lâm Khánh Hòa*.

*TRẦN HỮU NAM*

---

**Bài T12/512.** *Cho tam giác $ABC$ vuông tại $A$ nội tiếp đường tròn $(O)$. $A'$ đối xứng với $A$ qua $O$. $P$ là hình chiếu vuông góc của $A'$ trên đường trung trực của $BC$. Gọi $H_a, H_b, H_c$ lần lượt là trực tâm các tam giác $APA', BPA', CPA'$. Chứng minh rằng đường tròn $(H_a H_b H_c)$ tiếp xúc với $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/fig-08-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/512">
</figure>

*Lời giải.* Ta cần có một bổ đề.

*Bổ đề.* *Nếu $(TA, TB) \equiv (CA, CT) + (DT, DB) \pmod{\pi}$ thì các đường tròn $(TAC), (TBD)$ tiếp xúc với nhau tại $T$.*

Phép chứng minh bổ đề trên rất đơn giản, không trình bày ở đây.

*Trở lại giải bài toán T12.*

Gọi $Q$ là giao điểm thứ hai của $AP$ và $(O)$; $D, E, F$ theo thứ tự là giao điểm của $PH_a$ và $AO, AB, AC$; $(P)$ là đường tròn tâm $P$ bán kính $PB = PC$; $R, S$ theo thứ tự là giao điểm thứ hai của $(P)$ và các đường tròn $(BPQ), (CPQ)$.

Dễ thấy: $BE \equiv BA \perp BA'$; $DE \equiv DP \equiv PH_a \perp AA' \equiv DA'$; $QP \equiv QA \perp QA'$.

Do đó các bộ bốn điểm $(B, E, D, A')$ và $(P, Q, D, A')$ cùng thuộc một đường tròn.

Vậy $\overline{AB} \cdot \overline{AE} = \overline{AD} \cdot \overline{AA'} = \overline{AP} \cdot \overline{AQ}$. Điều đó có nghĩa là bốn điểm $B, E, P, Q$ cùng thuộc một đường tròn (1). Dễ thấy $H_b P \perp BA'; BA' \perp BA; H_b B \perp A'P; A'P \perp AH_a$. Do đó $H_b P \parallel AB; H_b B \parallel AH_a$.

Vì $AH_a \perp BC$ và $O$ là tâm đường tròn $(ABC)$ nên

$$(AB, AH_a) \equiv (AO, AC) \equiv (AA', AC) \pmod{\pi}.$$

Dễ thấy $EP \equiv H_a P \perp AA'; AB \parallel A'C \perp AC$.

Vậy $(H_b P, H_b B) \equiv (AB, AH_a) \equiv (AA', AC) \equiv (EP, EB) \pmod{\pi}$.

Do đó $H_b, P, B, E$ cùng thuộc một đường tròn (2). Từ (1) và (2) suy ra $H_b, B, P, Q, E$ cùng thuộc một đường tròn (3).

Tương tự $H_c, C, P, Q, F$ cùng thuộc một đường tròn (4). Dễ thấy $BH_b \perp A'P; CH_c \perp A'P$. Do đó $BH_b \parallel CH_c$. Từ đó, chú ý đến (3) và (4), suy ra

$$(QH_b, QH_c) \equiv (QH_b, QP) + (QP, QH_c) \pmod{\pi} \equiv (BH_b, BP) + (CP, CH_c) \equiv (PC, PB) \pmod{\pi} \quad (5).$$
$$(PH_b, PH_c) \equiv (PH_b, PQ) + (PQ, PH_c) \equiv (BH_b, BQ) + (CQ, CH_c) \pmod{\pi} \equiv (CQ, BQ) \equiv (CA', BA') \equiv -(A'B, A'C) \pmod{\pi} \quad (6).$$

Dễ thấy $EB \equiv AB \perp A'B; H_b P \perp A'B$. Do đó $EB \parallel H_b P$ (7). Từ (7) suy ra $B, P, H_b, E$ là bốn đỉnh của một hình thang cân ($EB \parallel H_b P$).

Kết hợp với $BP = SP$, suy ra $EH_b = BP = SP$. Do đó $EH_b = SP; EP \parallel H_b S$. Tương tự $FH_c = RP; FP \parallel H_c R$.

Vậy, chú ý rằng $SP = RP$, suy ra $EH_b = FH_c; EP \parallel H_b S; FP \parallel H_c R$ (8).

Từ (3) và (4), chú ý rằng $B, BH_b$ theo thứ tự là ảnh đối xứng của $C, CH_c$ qua $OP$, suy ra

$$(EH_b, EF) \equiv (EH_b, EP) \equiv (BH_b, BP) \equiv (CP, CH_c) \pmod{\pi} \equiv (FP, FH_c) \equiv (FE, FH_c) \equiv -(FH_c, FE) \pmod{\pi} \quad (9).$$

Từ (8) và (9) suy ra $E, F, H_b, H_c$ là bốn đỉnh của một hình thang cân ($EF \parallel H_b H_c \equiv H_b S$) (10).

Từ (3) và (10), chú ý rằng $BE \equiv AB \perp A'B; BH_b \perp A'P$, suy ra

$$(H_b H_c, H_b P) \equiv (PE, PH_b) \equiv (BE, BH_b) \equiv (A'B, A'P) \equiv -(A'P, A'B) \pmod{\pi} \quad (11).$$

Từ (6) và (11) suy ra các tam giác $PH_b H_c, A'BC$ đồng dạng ngược hướng (12). Dễ thấy

$$AE \equiv AB \perp A'B; AH_a \perp A'P; A'P \parallel BC; AA' \perp PD \equiv EH_a; AC \perp AB \equiv EA.$$

Do đó $(AE, AH_a) \equiv (A'B, A'P) \equiv (BA', BC) \equiv (AA', AC) \equiv (EH_a, EA) \pmod{\pi}$.

Kết hợp với $AE \equiv AB \perp AC$, suy ra $H_a E = H_a A$ (13). Từ (10) và (13) suy ra $H_a H_b = H_a H_c$ (14).

Từ (12) và (14), chú ý rằng $PH_a \parallel H_b H_c; PB = PC; A'P \parallel PC$, suy ra tập hợp $\triangle PH_b H_c \cup \{H_a\}$ và $\triangle A'BC \cup \{P\}$ là ảnh của nhau qua một phép đồng dạng ngược hướng (15).

Từ (15) suy ra $(H_a H_b, H_a H_c) \equiv -(PB, PC) \equiv (PC, PB) \pmod{\pi}$ (16).

Từ (5) và (16) suy ra $(QH_b, QH_c) \equiv (H_a H_b, H_a H_c) \pmod{\pi}$.

Nói cách khác $Q, H_a, H_b, H_c$ cùng thuộc một đường tròn (17). Từ (3) và (15), chú ý rằng $A'Q \equiv H_a Q$, suy ra:

$$(QB, QH_b) \equiv (BP, BH_b) \equiv (BP, H_a H_b) + (H_a H_b, BH_b) \pmod{\pi} \equiv (BP, H_a H_b) - (BH_b, H_a H_b)$$
$$\equiv (BP, H_a H_b) + (A'B, PB) \equiv (A'B, H_a H_b) \pmod{\pi} \equiv (A'B, A'Q) + (H_a Q, H_a H_b) \equiv (CB, CQ) + (H_a Q, H_a H_b) \pmod{\pi} \quad (18).$$

Từ (17) và (18), theo bổ đề trên, suy ra đường tròn $(H_a H_b H_c)$ tiếp xúc với $(O)$ tại $Q$.

*Nhận xét.* 1) Bài toán này khó, chỉ có 4 bạn tham gia giải: **Hà Nội:** *Lê Hoài An*, 10T1, THPT chuyên KHTN, ĐHQG Hà Nội, *Nguyễn Đức Minh*, 8A, THPT chuyên Hà Nội – Amsterdam; **Thừa Thiên Huế:** *Nguyễn Duy Phước*, 11T1, THPT chuyên Quốc Học Huế; **Bình Định:** *Nguyễn Huy Hoàng*, 10T, THPT chuyên Lê Quý Đôn.

2) Vì không sử dụng góc định hướng hoặc vì sử dụng góc định hướng chưa thành thạo nên lời giải của các bạn *Lê Hoài An, Nguyễn Đức Minh, Nguyễn Duy Phước* không khắc phục được tình trạng phép chứng minh phụ thuộc hình vẽ.

3) Bạn *Nguyễn Huy Hoàng* cho lời giải bằng phương pháp tọa độ, sau khi chứng minh một bổ đề khó (định lí Ptolemy mở rộng – định lí Purser).

*NGUYỄN MINH HÀ*

---

**Bài L1/512.** *Trên mặt nước có hai nguồn kết hợp đặt tại hai điểm $A$ và $B$, dao động cùng pha theo phương thẳng đứng, phát ra hai sóng có bước sóng $\lambda$. Trên đoạn $AB$ có $9$ vị trí mà ở đó các phần tử nước dao động với biên độ cực đại. $C$ và $D$ là hai điểm trên mặt nước sao cho $ABCD$ là hình vuông. $M$ là một điểm thuộc cạnh $CD$ và nằm trên vân cực đại giao thoa bậc nhất. Biết phần tử $M$ dao động ngược pha với các nguồn. Hãy xác định độ dài đoạn $AB$ theo bước sóng $\lambda$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/fig-08-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/512">
</figure>

*Lời giải.* Vì $M$ là cực đại giao thoa và ngược pha với nguồn, nên ta có:

$$\begin{cases} d_1 - d_2 = n\lambda \\ d_1 + d_2 = m\lambda \end{cases} \quad (1)$$

với $n$ là số nguyên lẻ, $m$ là số nguyên chẵn. Theo đề bài $n = 1$, nên:

$$\begin{cases} d_1 + d_2 > AB \\ 4\lambda \le AB \le 5\lambda \end{cases} \quad (2).$$

Từ (1) và (2) suy ra:

$$\begin{cases} d_1 - d_2 = \lambda \\ d_1 + d_2 = 10\lambda \end{cases} \Rightarrow \begin{cases} d_1 = 5{,}5\lambda \\ d_2 = 4{,}5\lambda \end{cases}$$

$$\sqrt{5{,}5^2\lambda^2 - AB^2} + \sqrt{4{,}5^2\lambda^2 - AB^2} = AB \Rightarrow AB = 4{,}376749\lambda.$$

*Nhận xét.* Chúc mừng các bạn có lời giải đúng cho đề ra kì này: *Đỗ Văn Dương*, 12CA, THPT Trần Văn Bảy, Phước Long, **Bạc Liêu**; *Trần Thị Kim Hoàng*, 12A2, THPT Nguyễn Việt Hồng, Q. Ninh Kiều, TP. Cần Thơ, **Cần Thơ**; *Cao Trung Hiếu*, 11A1, THPT Dương Quảng Hàm, **Hưng Yên**.

*ĐINH THỊ THÁI QUỲNH*

---

**Bài L2/512.** *Cho đoạn mạch điện xoay chiều chỉ chứa cuộn cảm thuần có hệ số tự cảm $L = \dfrac{1}{\pi}\text{ (H)}$. Đặt điện áp xoay chiều có tần số $50\text{ Hz}$ vào hai đầu đoạn mạch. Tại thời điểm điện áp hai đầu mạch có giá trị $100\sqrt{3}\text{ V}$ thì cường độ dòng điện trong mạch là $1\text{ A}$. Xác định điện áp hiệu dụng giữa hai đầu cuộn cảm.*

*Lời giải.* Cường độ dòng điện qua cuộn thuần cảm trễ pha hơn điện áp $\dfrac{\pi}{2}$. Giả sử $u = U_0 \cos\omega t$ suy ra $i = I_0 \cos(\omega t - \pi/2) = I_0 \sin\omega t$.

Ta có: $\left(\dfrac{u}{U_0}\right)^2 + \left(\dfrac{i}{I_0}\right)^2 = 1$. Thay các giá trị của $u, i$ và $I_0 = \dfrac{U_0}{Z_L} = \dfrac{U_0}{2\pi f L} = \dfrac{U_0}{100}$ vào biểu thức trên ta tìm được: $U_0 = 200\text{ V}$. Do đó: $U = \dfrac{U_0}{\sqrt{2}} = 100\sqrt{2}\text{ (V)}$.

*Nhận xét.* Các bạn có lời giải đúng: **Hải Phòng:** *Trần Trung Phúc*, 8A4, THCS Ngô Gia Tự, Hồng Bàng; **Cần Thơ:** *Trần Thị Kim Phụng*, 12A2, THPT Nguyễn Việt Hồng, Q. Ninh Kiều.

*NGUYỄN XUÂN QUANG*
