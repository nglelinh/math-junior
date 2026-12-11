---
layout: thtt_article
title: "Giới thiệu định lí Napoléon"
slug: "13-gioi-thieu-dinh-li-napoleon"
section: "Lịch sử Toán học"
author: "Nguyễn Văn Nho (NXB GD tại TP. Đà Nẵng)"
issue: 352
month: "10"
year: 2006
magazine_pages: "30–31, tiếp 28"
pages: "30–31, tiếp 28"
lang: vi
permalink: /thtt/352/13-gioi-thieu-dinh-li-napoleon/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/photos/banner-lich-su-toan.webp' | relative_url }}" alt="Lịch sử Toán học">
</figure>

*Nguyễn Văn Nho (NXB GD tại TP. Đà Nẵng)*

## 1. Định lí Napoléon

*Dựng ra phía ngoài tam giác $ABC$ ba tam giác đều $BCM$, $CAN$ và $ABP$. Khi đó, các tâm $Q, R, S$ của ba tam giác đều vừa dựng là các đỉnh của một tam giác đều.*

## 2. Một chút lịch sử về định lí Napoléon $^{[1]}$

Định lí Napoléon là một kết quả khá phổ biến trong toán học phổ thông. Thậm chí, tôi nghĩ các bạn đã từng gặp nó dưới dạng bài tập, nhưng đã không biết tên của nó. Tên gọi cho định lí này xuất hiện trên báo lần đầu tiên vào năm 1825 $^{[2]}$. Tiến sĩ Rutherford là tác giả bài báo, nhưng ông không phải là người đầu tiên phát minh. Mặc dù người ta thừa nhận rằng Napoléon Bonaparte là học sinh xuất sắc về Toán thời còn đi học, nhưng cho đến nay, không có bằng chứng để khẳng định rằng ông ta có mối liên hệ đến định lí này...

Các nhà nghiên cứu đã nhất trí rằng năng khiếu toán học là một yếu tố giúp Napoléon thành công trong lĩnh vực quân sự.

Sau khi trở thành Tổng tài thứ nhất $^{[3]}$, Napoléon đã hãnh diện khi được là thành viên của Viện Pháp quốc $^{[4]}$, ông mau chóng trở thành bạn bè gần gũi với các nhà toán học và khoa học thời đó, trong đó có Fourier, Monge, Laplace, Chaptal và Berthollet. Trong cuộc hành binh đến Ai Cập vào năm 1798, Napoléon đã mang theo 35000 quân cùng với một đội ngũ gồm 150 chuyên gia thuộc các lĩnh vực khác nhau, trong số đó có nhiều nhà toán học nổi tiếng thế giới như Monge, Fourier và Berthollet. Sau thắng lợi của cuộc hành binh này, nhiều nhà toán học đã nhận được chức vụ cao. Chẳng hạn, Laplace được đề bạt Bộ trưởng Bộ nội vụ, nhưng ông nhận trách nhiệm này chỉ trong 6 tuần. Có một giai thoại như sau: Khi Laplace tặng Napoléon bản sao một công trình lớn của mình, Napoléon xem qua và nói rằng trong tác phẩm này (về vũ trụ học) không hề có bóng dáng của Chúa – người đã sáng tạo. Laplace trả lời rằng: «Thưa ngài, tôi đã không cần đến giả thuyết đó».

Riêng về chuyện Napoléon có thực sự phát minh ra định lí Napoléon hay không, Coxeter và Greitzer đã viết:

> Nói rằng Napoléon có đủ kiến thức sâu sắc về Hình học nhằm chứng minh hoặc đưa ra định lí này thì cũng giống như nói rằng ông ta hiểu rõ Anh văn đến nỗi có thể sáng tạo ra một câu hồi văn (*palindrome* $^{[5]}$) nổi tiếng như là: **ABLE WAS I ERE I SAW ELBA.** $^{[6]}$

## 3. Một vài cách chứng minh định lí Napoléon

Trước tiên, ta có kết quả:

*Tích của hai phép quay $Q_1(O_1, \varphi_1)$ và $Q_2(O_2, \varphi_2)$ là một phép quay hay một phép tịnh tiến tùy theo tổng $\varphi_1 + \varphi_2 = \varphi$ của các góc quay không là hoặc là bội của $2\pi$ (radian).*

Việc chứng minh kết quả này xin dành cho bạn đọc. Thực ra, nó chính là một tính chất phổ biến của phép quay.

Giả sử tam giác $ABC$ đã cho có thứ tự vòng tròn của các đỉnh ngược chiều kim đồng hồ như hình 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/figures/napoleon-hinh-1.svg' | relative_url }}" alt="Hình 1 — Định lí Napoléon">
  <figcaption>Hình 1</figcaption>
</figure>

**Cách 1.** Xét hai phép quay có tâm lần lượt là $R, S$, góc quay cùng bằng $\dfrac{2\pi}{3}$, cùng chiều kim đồng hồ. Khi đó, theo kết quả trên, dễ dàng thấy được tích hai phép quay này là phép quay tâm $Q$, góc quay $\dfrac{\pi}{3}$, ngược chiều kim đồng hồ. Từ đó suy ra $QRS$ là tam giác đều.

**Cách 2.** Dễ thấy rằng $QBC$, $RCA$ và $SAB$ là ba tam giác cân đồng dạng có góc ở đáy $30^\circ$. Xét phép quay tâm $C$, góc quay $30^\circ$ ngược chiều kim đồng hồ và phép đồng dạng (dãn) tâm $C$, với tỉ số $k = \sqrt{3}$. Gọi $f$ là tích của hai phép biến hình này. Qua $f$, ta có $Q \mapsto M$, $R \mapsto A$.

Tiếp theo, xét phép quay tâm $B$, góc quay $30^\circ$ ngược chiều kim đồng hồ và phép đồng dạng (co) tâm $B$, với tỉ số $h = \dfrac{1}{\sqrt{3}}$. Gọi $g$ là tích của hai phép biến hình này. Qua $g$, ta có $M \mapsto Q$, $A \mapsto S$. Xét tích $g \circ f$. Dễ thấy rằng qua đó, ta có $Q \mapsto Q$, $R \mapsto S$.

Mặt khác, $k \cdot h = \sqrt{3} \cdot \dfrac{1}{\sqrt{3}} = 1$, tổng hai góc quay là $60^\circ$ nên $g \circ f$ chính là một phép quay tâm $Q$, góc $60^\circ$, ngược chiều kim đồng hồ, biến $R$ thành $S$. Vậy $QRS$ là một tam giác đều. Ta được điều phải chứng minh.

**Cách 3.** Sử dụng phương pháp tọa độ, chứng tỏ ba cạnh $PQ, QR, RP$ bằng nhau.

Chọn hệ trục vuông góc sao cho $BA$ nằm trên trục hoành, $B$ là gốc tọa độ.

Gọi $I, J$ lần lượt là trung điểm $BC$ và $AC$. Dễ dàng tính được $IQ = \dfrac{a}{\sqrt{12}}$. Từ đó, với các thành phần $x, y, u, v$ và $m, n$ như hình 2, ta có
$$m^2 + n^2 = \frac{a^2}{12} \quad \text{và} \quad \frac{m}{n} = \frac{y}{x}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/figures/napoleon-hinh-2.svg' | relative_url }}" alt="Hình 2 — Chứng minh định lí Napoléon bằng phương pháp tọa độ">
  <figcaption>Hình 2</figcaption>
</figure>

Tiếp theo, để ý $x^2 + y^2 = a^2$, ta được
$$m = \frac{y}{\sqrt{12}} \quad \text{và} \quad n = \frac{x}{\sqrt{12}}.$$
Tương tự, ta cũng có
$$u^2 + v^2 = \frac{b^2}{12}, \quad \frac{u}{v} = \frac{y}{c - x} \quad \text{và} \quad y^2 + (c - x)^2 = b^2,$$
từ đó
$$u = \frac{y}{\sqrt{12}}, \quad v = \frac{c - x}{\sqrt{12}}.$$
Tọa độ của $Q$ và $R$ là
$$Q\left(\frac{x}{2} - m;\, \frac{y}{2} + n\right) \quad \text{và} \quad R\left(\frac{c + x}{2} + u;\, \frac{y}{2} + v\right).$$
Bình phương khoảng cách $QR$ là
$$\begin{aligned}
QR^2 &= \left(\frac{x}{2} - m - \frac{c + x}{2} - u\right)^2 + \left(\frac{y}{2} + n - \frac{y}{2} - v\right)^2 \\
&= \left(-\frac{c}{2} - u - m\right)^2 + (n - v)^2 \\
&= \left(\frac{c}{2} + \frac{2y}{\sqrt{12}}\right)^2 + \left(\frac{-c + 2x}{\sqrt{12}}\right)^2 \\
&= \frac{c^2}{4} + \frac{cy}{\sqrt{3}} + \frac{y^2}{3} + \frac{c^2}{12} - \frac{cx}{3} + \frac{x^2}{3}.
\end{aligned}$$
Do $x^2 + y^2 = a^2$ và $2cx = a^2 - b^2 + c^2$ nên
$$QR^2 = \frac{a^2 + b^2 + c^2}{6} + \frac{cy}{\sqrt{3}} = \frac{a^2 + b^2 + c^2}{6} + \frac{2S_{ABC}}{\sqrt{3}}.$$
Do vậy, nếu hoán vị $a, b, c$ thì $QR$ không đổi. Từ đó suy ra cả ba đoạn $QR, RP, PQ$ đều bằng nhau, nghĩa là tam giác $PQR$ đều.

### Chú thích

1. Theo `http://www.mathpages.com/home/kmath270/kmath270.htm`
2. Dr. W. Rutherford, trong *The Ladies Diary*.
3. *First Consul*, chức vụ cao nhất trong nghị viện La Mã (cổ) và nghị viện Pháp thời đó.
4. *Institute de France* (cơ quan lãnh đạo Hội khoa học Pháp).
5. *Palindrome* có nghĩa là câu đọc xuôi ngược giống nhau. Trong Toán học, các số đọc xuôi ngược giống nhau, chẳng hạn $1345431$, cũng được gọi là số hồi văn Palindrome.
6. *«The possibility of [Napoléon] knowing enough geometry for this feat is as questionable as the possibility of his knowing enough English to compose the famous palindrome, ABLE WAS I ERE I SAW ELBA.»* Câu nói này là khẳng định dứt khoát rằng Napoléon không sáng tạo định lí này. Chúng ta biết, Napoléon rất yếu tiếng Anh, tuy nhiên, về cuối đời, khi bị giam ở đảo, ông miệt mài học tiếng Anh. Để ý, ERE là từ cổ, bây giờ là BEFORE.
