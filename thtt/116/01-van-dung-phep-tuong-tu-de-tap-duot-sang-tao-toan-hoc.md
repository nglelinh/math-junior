---
layout: thtt_article
title: "Vận dụng phép tương tự để tập dượt sáng tạo toán học (Tiếp theo kỳ trước)"
slug: "01-van-dung-phep-tuong-tu-de-tap-duot-sang-tao-toan-hoc"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Quốc Trinh"
issue: 116
month: "12"
year: 1980
magazine_pages: "1–4"
lang: vi
permalink: /thtt/116/01-van-dung-phep-tuong-tu-de-tap-duot-sang-tao-toan-hoc/
---

G. PÔLYA đã nhấn mạnh về vai trò của phép tương tự như sau: «Có thể là sẽ không có một phát minh nào trong toán học sơ cấp cũng như trong toán học cao cấp, thậm chí trong bất cứ lĩnh vực nào nếu ta không dùng những thao tác tư duy đó (khái quát hóa, đặc biệt hóa, tương tự,...) đặc biệt là nếu không dùng phép tương tự».

Tuy nhiên như đã nói ở phần trên, phép tương tự cho ta một dự đoán: điều dự đoán đó có thể đúng, có thể sai (tùy từng trường hợp).

**VÍ DỤ 5.** Về số học và đại số, một số bạn ở lớp dưới thường phạm sai lầm khi làm toán vì suy đoán qua «tương tự» những kết quả.

a) Thấy rằng phép cộng và phép nhân có một số tính chất giống nhau như: tính kết hợp, tính giao hoán, có phép toán ngược, nên vài bạn đã:

- từ $\dfrac{ac}{bc} = \dfrac{a}{b}$ (đúng) suy ra $\dfrac{a + c}{b + c} = \dfrac{a}{b}$ (sai),
- từ $\sqrt{a^2 b^2} = ab$ (đúng) suy ra $\sqrt{a^2 + b^2} = a + b$ (sai).

Cũng có bạn từ $m n a = n m a$ (đúng) suy ra $m \sin \alpha = \sin m\alpha$ (sai).

b) Sau đây là các định lý về tính chất chia hết của các số cho $3$, cho $9$ (*Sách Số học — lớp năm — tập I — Nhà xuất bản Giáo dục*):

«Tất cả các số mà tổng các chữ số chia hết cho $3$ đều chia hết cho $3$ và chỉ các số đó mới chia hết cho $3$».

«Tất cả các số mà tổng các chữ số chia hết cho $9$ đều chia hết cho $9$ và chỉ các số đó mới chia hết cho $9$».

Từ các định lý đó, một số bạn đã công nhận rằng:

*Nếu tổng các chữ số của một số chia hết cho $27$ thì số đó chia hết cho $27$.*

Ta dùng phản ví dụ sau để bác bỏ điều đó: số $272745$ có tổng các chữ số là $27$ chia hết cho $27$, nhưng $272745$ không chia hết cho $27$.

c) Nguy hiểm hơn nữa, không phải chỉ vì tưởng «tương tự», mà cả vì không «cảnh giác» khi giải toán nên một số bạn đã phạm sai lầm khi làm bài tập sau:

**Bài tập.** Có phải $a = 1$, $b = 2$, $c = 3$ là nghiệm của hệ phương trình sau không?

$$\begin{cases}
a + b + c = 6 & (1) \\
a + 2b + 3c = 14 & (2) \\
17a + 34b + 100c = 384 & (3)
\end{cases}$$

Một số bạn chỉ thay $a = 1$, $b = 2$, $c = 3$ vào $(1)$ và kết luận ngay rằng: $a = 1$, $b = 2$, $c = 3$ là nghiệm của hệ phương trình trên! Nhiều bạn khác thay $a = 1$, $b = 2$, $c = 3$ vào $(1)$ và $(2)$ rồi cũng kết luận như vậy!

Nhưng nếu thay $a = 1$, $b = 2$, $c = 3$ vào $(3)$ thì:

$$17 \cdot 1 + 34 \cdot 2 + 100 \cdot 3 = 385 \neq 384.$$

Vậy phải đâu $a = 1$, $b = 2$, $c = 3$ là nghiệm của hệ trên.

---

**VÍ DỤ 6.** Trong hình học phẳng ta có thể xem hình tam giác như tương tự với hình tứ giác vì chúng là những trường hợp đặc biệt của hình đa giác, chúng là những hình tạo bởi các đường gấp khúc kín.

Học xong định lý Hêrông về diện tích $S$ của hình tam giác có các cạnh $a, b, c$ và chu vi $2p$:

$$S = \sqrt{p(p-a)(p-b)(p-c)},$$

có bạn học sinh lớp tám đã dự đoán rằng diện tích $S$ của hình tứ giác lồi có các cạnh $a, b, c, d$ và chu vi $2p$ là:

$$S = \sqrt{p(p-a)(p-b)(p-c)(p-d)}. \tag{1}$$

Ta kiểm tra xem điều dự đoán đó đúng hay sai.

Với hình vuông thì $a = b = c = d$ và $p = 2a$, nên từ $(1)$ ta có:

$$S = \sqrt{2a \cdot a \cdot a \cdot a \cdot a} = a^2\sqrt{2a}.$$

Vậy $(1)$ là sai đối với hình vuông vì diện tích hình vuông có cạnh $a$ là $a^2$.

Nếu ta bỏ thừa số $p$ đầu tiên dưới dấu căn bậc hai tức lấy

$$S = \sqrt{(p-a)(p-b)(p-c)(p-d)} \tag{2}$$

thì với hình vuông từ $(2)$ ta suy ra diện tích

$$S = \sqrt{a^4} = a^2.$$

Vậy công thức $(2)$ đúng với hình vuông.

Thử công thức $(2)$ với hình chữ nhật, với hình thang cân ta cũng có kết quả đúng về diện tích các hình đó.

Nhưng công thức $(2)$ không đúng với hình bình hành nói chung. Từ đó ta dự đoán rằng $(2)$ là công thức Hêrông mở rộng cho diện tích của tứ giác nội tiếp đường tròn (hình vuông, hình chữ nhật, hình thang cân,...).

Sau đó ta chứng minh $(2)$ và thấy $(2)$ đúng là công thức tính diện tích của tứ giác nội tiếp đường tròn.

Từ công thức Hêrông với hình tam giác nếu công nhận công thức $(1)$ là công thức để tính diện tích của tứ giác bất kỳ có cạnh $a, b, c, d$, thì phạm sai lầm. Ngoài ra ta còn chứng minh được thêm rằng:

«Nếu tứ giác có cạnh $a, b, c, d$ là nội tiếp trong đường tròn này và ngoại tiếp một đường tròn khác thì diện tích $S$ của nó thỏa mãn hệ thức $S^2 = abcd$». $(3)$

Bạn hãy chứng minh đầy đủ công thức $(2)$ và $(3)$ này.

---

**VÍ DỤ 7.** Qua các bài toán $5', 6', 7'$ ở ví dụ 2, ví dụ 4 và vài định lý nói trên, các kết quả mà ta dùng phép tương tự để suy ra từ hình tam giác cho hình tứ diện đều như nhau cả về tính chất và về hệ số các đại lượng.

Nhưng các ví dụ 5, ví dụ 6 khuyên ta nên «cảnh giác» với phép tương tự: Điều ta dự đoán không phải bao giờ cũng êm ả, trôi chảy, trơn tru như ta tưởng.

*Ta hoàn toàn tỉnh táo để chấp nhận điều đó.*

Bạn hãy lưu ý so sánh các kết quả ở các bài toán tương tự sau đây thì rõ.

### So sánh các bài toán tương tự trong mặt phẳng và trong không gian

| Trong mặt phẳng (Hình tam giác) | Trong không gian (Hình tứ diện) |
| --- | --- |
| **Bài toán 8.** Với điểm $O$ bất kỳ trong hình tam giác (hay trên một cạnh của nó) và $k_a, k_b, k_c$ là khoảng cách từ $O$ lần lượt đến các cạnh $a, b, c$ thì $ak_a + bk_b + ck_c = 2S$, $S$ là diện tích của hình tam giác. | **Bài toán 8'.** Với điểm $O$ bất kỳ trong hình tứ diện (hay trên một mặt của nó) và $k_a, k_b, k_c, k_d$ là khoảng cách từ $O$ đến các mặt lần lượt có diện tích là $a, b, c, d$, thì $ak_a + bk_b + ck_c + dk_d = 3V$, $V$ là thể tích của hình tứ diện. |
| **Bài toán 9.** Gọi $r, R_a, R_b, R_c$ lần lượt là bán kính đường tròn nội tiếp và bán kính các đường tròn bàng tiếp của hình tam giác thì $\dfrac{1}{r} = \dfrac{1}{R_a} + \dfrac{1}{R_b} + \dfrac{1}{R_c}$. | **Bài toán 9'.** Gọi $r, R_a, R_b, R_c, R_d$ lần lượt là bán kính mặt cầu nội tiếp và bán kính các mặt cầu bàng tiếp của hình tứ diện thì $\dfrac{2}{r} = \dfrac{1}{R_a} + \dfrac{1}{R_b} + \dfrac{1}{R_c} + \dfrac{1}{R_d}$. |

Sau đây ta tóm tắt sự chứng minh **bài toán 9'**.

Gọi $O$ là tâm mặt cầu nội tiếp tứ diện $ABCD$; $E$ là tâm mặt cầu bàng tiếp trong góc tam diện đỉnh $A$; $a, b, c, d$ lần lượt là diện tích các mặt của tứ diện đối diện với các đỉnh $A, B, C, D$.

Thế thì:

$$V_{ABCDE} = V_{ABCD} + V_{EBCD},$$

mà

$$V_{ABCD} = (a + b + c + d)r/3, \qquad V_{EBCD} = aR_a/3,$$

nên

$$V_{ABCDE} = (a + b + c + d)r/3 + aR_a/3. \tag{1}$$

Mặt khác:

$$\begin{aligned}
V_{ABCDE} &= V_{ABCE} + V_{ABDE} + V_{ACDE} \\
&= dR_a/3 + cR_a/3 + bR_a/3 \\
&= R_a(b + c + d)/3.
\end{aligned} \tag{2}$$

Vậy so sánh $(1)$ và $(2)$ thì

$$(a + b + c + d)r/3 + aR_a/3 = R_a(b + c + d)/3$$

hay

$$(a + b + c + d)r/3 = R_a(b + c + d)/3 - aR_a/3,$$

tức

$$V_{ABCD} \text{ (viết tắt là } V\text{)} = R_a(b + c + d - a)/3.$$

Từ đó

$$1/R_a = (b + c + d - a)/3V. \tag{3}$$

Ta có các kết quả tương tự sau đây:

$$\begin{aligned}
1/R_b &= (a + c + d - b)/3V & (4) \\
1/R_c &= (a + b + d - c)/3V & (5) \\
1/R_d &= (a + b + c - d)/3V & (6)
\end{aligned}$$

Cộng vế với vế các đẳng thức $(3), (4), (5), (6)$ thì

$$1/R_a + 1/R_b + 1/R_c + 1/R_d = 2(a + b + c + d)/3V.$$

Mà $3V/(a + b + c + d) = r$.

Vậy:

$$\frac{1}{R_a} + \frac{1}{R_b} + \frac{1}{R_c} + \frac{1}{R_d} = \frac{2}{r}.$$

(Trong khi đó ở bài toán 9 thì $1/R_a + 1/R_b + 1/R_c = 1/r$).

Những sự khác nhau về kết quả ở các đẳng thức trên là *tất yếu và không phải hiếm hoi* giữa các tính chất của các đối tượng trong hình học phẳng và trong hình học không gian.

Ở ví dụ 4 ta thấy các điểm tương tự giữa các đối tượng trên nhưng sau đây là những điểm khác nhau:

- **Trong mặt phẳng:**
  - Hai đường thẳng cùng vuông góc với đường thẳng thứ ba thì song song với nhau.
- **Trong không gian:**
  - Hai đường thẳng cùng vuông góc với đường thẳng thứ ba thì có thể không song song với nhau.
  - Hai mặt phẳng cùng vuông góc với mặt phẳng thứ ba thì có thể không song song với nhau.
  - *(Ghi chú số hóa: Dòng cuối góc dưới bên phải trang 3 ở bản in gốc bị khuất mép giấy về tính chất giao điểm trong không gian.)*

---

**VÍ DỤ 8.** Tiếp đây ta lưu ý đến một kết quả ngụy biện

$$0 = +1 = -1 = 1/2$$

có ý nghĩa lịch sử khá thú vị (ở thế kỷ thứ 18). Bài toán đặt ra là: Tính tổng vô hạn (chuỗi):

$$1 - 1 + 1 - 1 + \dots \tag{1}$$

Người ta đã đưa ra bốn cách tính tổng đó. Đặt tổng đó là $x$.

*Cách 1.*

$$\begin{aligned}
x &= (1 - 1) + (1 - 1) + (1 - 1) + \dots \\
x &= 0 + 0 + 0 + \dots \\
x &= 0.
\end{aligned}$$

*Cách 2.*

$$\begin{aligned}
x &= 1 - (1 - 1) - (1 - 1) - \dots \\
x &= 1 - 0 - 0 - \dots \\
x &= 1.
\end{aligned}$$

*Cách 3.*

$$\begin{aligned}
x &= -1 + 1 - 1 + 1 - 1 + \dots \\
x &= -1 + (1 - 1) + (1 - 1) + \dots \\
x &= -1.
\end{aligned}$$

Vậy từ ba cách tính đó ta suy ra

$$0 = +1 = -1 \text{ (!)}$$

Ngoài ra nhà toán học người Italia Gơviđơ Gơranđi nêu ra cách tính tổng đó như sau:

*Cách 4.*

$$x = 1 - 1 + 1 - 1 + \dots$$

nên

$$x - 1 = -1 + 1 - 1 + \dots$$

nghĩa là

$$x - 1 = -x,$$

do đó

$$x = 1/2.$$

Vậy qua bốn cách giải trên thì

$$0 = +1 = -1 = 1/2 \text{ (!)}$$

Xung quanh vấn đề này đã xảy ra một cuộc tranh luận bằng thư từ lâu dài và sôi nổi của một số nhà toán học trong đó có Gơranđi, Vônphơ, Vadinhông, Lainit, Iacốp, Becnuli, Ơle.

Ví dụ trên là một điển hình về sai lầm khi vận dụng phép tương tự: với ba cách giải đầu người ta đã áp dụng tính chất kết hợp của tổng hữu hạn các số hạng cho tổng vô hạn các số hạng (chuỗi) $(1)$ trên.

Một tổng hữu hạn các số hạng không phụ thuộc vào thứ tự của các số hạng. Nhưng vận dụng tính chất đó cho chuỗi trên thì sai lầm...

Cuộc tranh luận thú vị đó của các nhà toán học thế kỷ 18 đã được giải quyết khi người ta đã xác lập khái niệm chính xác về các chuỗi hội tụ và các chuỗi phân kỳ, phân biệt những tính chất khác nhau về tổng hữu hạn và tổng vô hạn các số hạng. Sau này các bạn sẽ học các vấn đề đó ở môn Giải tích ở bậc đại học.

---

**§ 3.** Tóm lại như chúng ta đã rõ: phép tương tự gợi cho chúng ta những dự đoán để sáng tạo trong toán học. Trong một số trường hợp điều ta dự đoán đúng; trong một số trường hợp khác điều ta dự đoán lại sai.

Chúng ta có thể xem một đối tượng ban đầu là tương tự với một số đối tượng khác nhau theo các góc độ nhìn khác nhau, tùy theo *dấu hiệu (hay thuộc tính)* mà chúng ta đang nghiên cứu. Chính với cách nhìn với các góc độ khác nhau đó mà chúng ta mở rộng được phạm vi nghiên cứu, chúng ta chủ động tạo ra nhiều khả năng sáng tạo toán học.

Để nâng cao độ chính xác của các kết quả dự đoán nhờ phép tương tự, chúng ta cần lưu ý các điều kiện sau:

1. Hai đối tượng đem ra so sánh càng có nhiều dấu hiệu chung (thuộc tính chung) thì độ chính xác của kết quả dự đoán qua phép tương tự càng cao.
2. Các dấu hiệu của hai đối tượng đó càng nhiều vẻ thì độ chính xác của kết quả dự đoán qua phép tương tự càng cao.
3. Càng nhiều dấu hiệu chung mà bản chất thì kết quả dự đoán qua phép tương tự dễ chính xác hơn.
4. Mối quan hệ giữa các dấu hiệu chung với dấu hiệu định xét đến có tính quy luật sẽ nâng cao độ chính xác về kết quả dự đoán qua phép tương tự.
5. Sự khác nhau về bản chất giữa hai đối tượng đem ra so sánh càng ít thì độ chính xác về kết luận dự đoán nhờ phép tương tự càng cao.

Chúc các bạn đạt nhiều kết quả mới trong việc học toán khi vận dụng các phép «Suy luận có lý» nói chung và phép tương tự nói riêng.
