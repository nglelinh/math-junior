---
layout: thtt_article
title: "Vài sự kiện lịch sử về dãy số"
slug: "13-vai-su-kien-lich-su-ve-day-so"
section: "Lịch sử toán học"
author: "Nguyễn Phú Lộc"
issue: 333
month: "03"
year: 2005
magazine_pages: "25–26"
pages: "25–26"
lang: vi
permalink: /thtt/333/13-vai-su-kien-lich-su-ve-day-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/333/photos/banner-lich-su-toan.webp' | relative_url }}" alt="Chuyên mục Lịch sử toán học">
</figure>

*Nguyễn Phú Lộc (Khoa Sư phạm, Đại học Cần Thơ)*

Dãy số được học sinh phổ thông học trong chương trình Đại số và Giải tích lớp 11. Khái niệm này thật sự xuất hiện từ thời cổ Hy Lạp và nhiều nước khác trên thế giới như ở Trung Quốc vào thế kỉ thứ 13 và 14. Ở Châu Âu cũng nhiều nhà toán học có sử dụng và nghiên cứu dãy số như Oresme (1325–1382), Stevin (1548–1620), Galileo (1564–1642), Pascal (1623–1662), Fermat (1601–1665), Descartes (1596–1650), Newton (1642–1727), Leibniz (1646–1716), Brook Taylor (1685–1731), Colin Maclaurin (1698–1746),...

Trong khuôn khổ bài viết, ở đây chúng tôi chỉ xin giới thiệu một số phát hiện về dãy số của ba nhà toán học Archimedes, Fibonacci, Leibniz mà các bạn học sinh trung học phổ thông có thể hiểu được.

### 1. Archimedes và chuỗi hình học

Dãy số đã xuất hiện từ cổ Hy Lạp khi nhiều nhà toán học cổ đã dùng phương pháp "vét cạn" (lập luận dựa theo dãy số) để đo diện tích các hình. Đặc biệt Archimedes (287–212 trước Công nguyên) đã sử dụng một kĩ thuật lập luận được gọi là *"Phương pháp"* (*method*) để đạt được một số kết quả đáng chú ý về diện tích các hình và thể tích các khối. Chẳng hạn, khi tìm ra công thức diện tích phần giới hạn bởi một cung parabol và dây cung luôn bằng $\frac{4}{3}$ tích của đáy với chiều cao, Archimedes đã giải một bài toán về dãy số (bằng trực giác):

$$1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \frac{1}{4^n} + \dots = \frac{4}{3}.$$

Để đạt được kết quả trên, Archimedes nhận thấy rằng:

$$\frac{1}{4^k} + \frac{1}{3}\cdot\frac{1}{4^k} = \frac{1}{3}\cdot\frac{1}{4^{k-1}}.$$

Do đó:

$$1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \left(\frac{1}{4^n} + \frac{1}{3}\cdot\frac{1}{4^n}\right) = 1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \left(\frac{1}{4^{n-1}} + \frac{1}{3}\cdot\frac{1}{4^{n-1}}\right) = \dots = 1 + \frac{1}{4} + \frac{1}{3}\cdot\frac{1}{4} = \frac{4}{3}.$$

Kết quả trên dẫn đến

$$1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \left(\frac{1}{4^n} + \frac{1}{3}\cdot\frac{1}{4^n}\right) = \frac{4}{3} \qquad (*).$$

Khi $n$ thật lớn, từ $(*)$ suy ra

$$1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \frac{1}{4^n} + \dots = \frac{4}{3}.$$

Mặc dù Archimedes làm việc trong điều kiện chưa có những khái niệm giới hạn chính xác như sau này (của Newton và Leibniz), ông đã khám phá ra nhiều yếu tố của ngành Giải tích hiện đại về dãy và chuỗi.

### 2. Fibonacci và bài toán thỏ đẻ con

Nhà toán học người Ý tên là Fibonacci (1170–1240) đã khám phá ra một dãy số tự nhiên (gọi là dãy Fibonacci) trong đó mỗi số bằng tổng của hai số đứng ngay trước nó ($1, 1, 2, 3, 5, 8, \dots$) từ bài toán *"thỏ đẻ con"* trong cuốn sách *Liber abbaci* (*Sách về bàn tính*):

> *Giả sử thỏ đẻ con theo quy luật là: một đôi thỏ cứ mỗi tháng đẻ được một đôi thỏ con, mỗi đôi thỏ con sau 2 tháng lại bắt đầu sinh một đôi thỏ nữa, rồi sau đó mỗi tháng tiếp tục đẻ ra một đôi thỏ,... và giả sử tất cả các thỏ đều sống. Hỏi nếu có một đôi thỏ nuôi từ tháng giêng và đẻ vào tháng hai thì đến cuối năm có bao nhiêu chú thỏ?*

Dãy số Fibonacci có những tính chất đặc sắc và sau này người ta tìm thấy nhiều ứng dụng trong toán học và khoa học.

### 3. Leibniz và tổng các hiệu số liên tiếp

Nhà toán học Đức Leibniz – người phát minh ra phép tính vi – tích phân đã từng có những kết quả thú vị xung quanh dãy số. Khi đến Paris năm 1672, ông đã chú ý đến sự kiện lí thú về tổng của các hiệu của các số hạng liên tiếp của một dãy số:

Cho một dãy số $a_1, a_2, \dots, a_n$. Xét dãy số $d_2, d_3, \dots, d_n$ với $d_i = a_i - a_{i-1}$. Lúc này ta có

$$d_2 + d_3 + \dots + d_n = (a_2 - a_1) + (a_3 - a_2) + \dots + (a_n - a_{n-1}) = a_n - a_1 \qquad (**).$$

Chẳng hạn, Leibniz quan sát dãy hiệu của dãy bình phương các số tự nhiên liên tiếp $0, 1, 4, \dots, n^2$ là dãy các số lẻ liên tiếp $1, 3, 5, \dots, 2n-1$ bởi vì $i^2 - (i-1)^2 = 2i - 1$. Suy ra

$$1 + 3 + 5 + \dots + (2n-1) = n^2 \qquad (1).$$

Cộng $2 + 4 + \dots + 2n$ vào hai vế của (1):

$$1 + 2 + 3 + \dots + 2n = \big(1+3+\dots+(2n-1)\big) + \big(1+3+\dots+(2n-1)\big) + n = n^2 + n^2 + n = \frac{2n}{2}(2n+1) \qquad (2).$$

Cộng hai vế của (2) với $(2n+1)$:

$$1 + 2 + 3 + \dots + 2n + (2n+1) = \frac{2n+1}{2}(2n+2) \qquad (3).$$

Từ (2) và (3) có kết quả tổng quát $1 + 2 + \dots + n = \frac{n}{2}(n+1)$ với mọi $n \in \mathbb{N}^*$.

Nếu áp dụng $(**)$ cho dãy $0, 1, 8, \dots, n^3$ ta đạt được

$$3\sum_{i=1}^{n} i^2 - 3\sum_{i=1}^{n} i + n = n^3 \implies 3\sum_{i=1}^{n} i^2 - 3\cdot\frac{n}{2}(n+1) + n = n^3.$$

Giải phương trình này ta có:

$$\sum_{i=1}^{n} i^2 = 1^2 + 2^2 + \dots + n^2 = \frac{n}{6}(n+1)(2n+1).$$

Mở rộng sang chuỗi vô hạn: giả sử $b_i = a_i - a_{i+1}$, khi đó $b_1 + b_2 + \dots + b_n = a_1 - a_{n+1}$. Nếu $\lim a_n = 0$ thì

$$\sum_{n=1}^{\infty} b_n = a_1 \qquad (4).$$

Áp dụng (4) cho cấp số nhân $1, a, a^2, \dots$ ($|a| < 1$) với hiệu $(1-a), (1-a)a, (1-a)a^2, \dots$ có $\sum_{n=0}^{\infty}(1-a)a^n = 1$, suy ra $\sum_{n=0}^{\infty} a^n = \frac{1}{1-a}$.

Áp dụng (4) cho dãy nghịch đảo các số lẻ $1, \frac{1}{3}, \frac{1}{5}, \dots$ ta dễ dàng chứng minh được:

$$\frac{1}{1\cdot 3} + \frac{1}{3\cdot 5} + \frac{1}{5\cdot 7} + \dots = \frac{1}{2}.$$

Tại Paris, khi Leibniz đến thăm Christiaan Huygens (1629–1695), Huygens đã đề nghị Leibniz tìm tổng của chuỗi nghịch đảo các số tam giác:

$$\frac{1}{1} + \frac{1}{3} + \frac{1}{6} + \dots + \frac{1}{n(n+1)/2} + \dots$$

Vì $\frac{1}{n(n+1)} = \frac{1}{n} - \frac{1}{n+1}$ nên

$$\frac{1}{2} + \frac{1}{6} + \frac{1}{12} + \dots + \frac{1}{n(n+1)} + \dots = 1 \qquad (***).$$

Nhân hai vế với $2$ được tổng chuỗi của Huygens bằng $2$ *(ghi chú: trong bản in gốc ghi nhầm vế phải $(***)$ là $\frac{1}{2}$ và tổng bằng $1$, thực tế $\sum_{n=1}^\infty \frac{1}{n(n+1)} = 1$ và $\sum_{n=1}^\infty \frac{2}{n(n+1)} = 2$)*.

**Tài liệu tham khảo:**
- Edwards, C. H., *The Historical Development of the Calculus*, Springer-Verlag, New York (1937).
- Katz, V. J., *A History of Mathematics – An Introduction*, Addison Wesley, Amsterdam (1998).
