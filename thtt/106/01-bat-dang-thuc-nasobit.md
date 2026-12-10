---
layout: thtt_article
title: "Một cách chứng minh bất đẳng thức Na-sơ-bit mở rộng với n = 4, 5, 6"
slug: "01-bat-dang-thuc-nasobit"
section: "Bài viết chuyên đề"
author: "Ngô Cảnh Hưng và Trần Quang"
issue: 106
month: 1
year: 1979
magazine_pages: "1–2"
lang: vi
permalink: /thtt/106/01-bat-dang-thuc-nasobit/
---

Các bạn thân mến!

Cách đây hơn sáu năm, trên số báo 66, thầy giáo Phan Đức Chính đã nói «câu chuyện không đơn giản về một bài toán đơn giản». Đó là câu chuyện về bất đẳng thức Na-sơ-bit mở rộng. Bất đẳng thức đó như sau:

*Nếu $a_1, a_2, \dots, a_n > 0$, thì*

$$\frac{a_1}{a_2 + a_3} + \frac{a_2}{a_3 + a_4} + \dots + \frac{a_{n-1}}{a_n + a_1} + \frac{a_n}{a_1 + a_2} \ge \frac{n}{2} \tag{1}$$

Suốt 50 năm, nhiều người đã tìm cách chứng minh bất đẳng thức này và mãi đến năm 1958 Mooc-đen mới tìm được một cách chứng minh cho $n = 4, 5, 6$, chấm dứt một thời gian dài bài toán chưa có lời giải.

Sau khi được biết «câu chuyện không đơn giản» mà người kể chuyện lại chưa cho biết cách chứng minh của Mooc-đen như thế nào, và sau khi xem cách chứng minh bất đẳng thức nói trên cho trường hợp $n = 4$ trong bài viết của anh *Lê Quốc Hán* đăng trên số báo 88, chúng tôi đã lao vào chứng minh bất đẳng thức này với một niềm say mê không biết mệt mỏi. Sau nhiều lần thất bại, chúng tôi đã tìm ra lời giải khá gọn cho các trường hợp $n = 4, 5, 6$.

Sau đây là cách chứng minh của chúng tôi.

Từ bất đẳng thức Bu-nhia-cốp-xki

$$(x_1^2 + x_2^2 + \dots + x_n^2)(y_1^2 + y_2^2 + \dots + y_n^2) \ge (x_1 y_1 + x_2 y_2 + \dots + x_n y_n)^2$$

trong đó các $x_i, y_i$ ($i = 1, 2, \dots, n$) là số thực tùy ý, đặt

$$x_1 = \frac{a_1}{\sqrt{a_1(a_2 + a_3)}}, \quad x_2 = \frac{a_2}{\sqrt{a_2(a_3 + a_4)}}, \quad \dots, \quad x_n = \frac{a_n}{\sqrt{a_n(a_1 + a_2)}};$$

$$y_1 = \sqrt{a_1(a_2 + a_3)}, \quad y_2 = \sqrt{a_2(a_3 + a_4)}, \quad \dots, \quad y_n = \sqrt{a_n(a_1 + a_2)},$$

ta được

$$\left[\frac{a_1^2}{a_1(a_2 + a_3)} + \frac{a_2^2}{a_2(a_3 + a_4)} + \dots + \frac{a_n^2}{a_n(a_1 + a_2)}\right] \times \big[a_1(a_2 + a_3) + a_2(a_3 + a_4) + \dots + a_n(a_1 + a_2)\big] \ge (a_1 + a_2 + \dots + a_n)^2$$

hay

$$\frac{a_1}{a_2 + a_3} + \dots + \frac{a_n}{a_1 + a_2} \ge \frac{(a_1 + \dots + a_n)^2}{a_1(a_2 + a_3) + \dots + a_n(a_1 + a_2)}.$$

Để chứng minh (1) ta chỉ cần chứng minh vế phải của bất đẳng thức trên không nhỏ hơn $n/2$, tức là chứng minh bất đẳng thức (2) sau đây:

$$(a_1 + \dots + a_n)^2 \ge \frac{n}{2} \big[a_1(a_2 + a_3) + \dots + a_n(a_1 + a_2)\big] \tag{2}$$

### 1. Với $n = 4$

Bất đẳng thức cần chứng minh là

$$(a_1 + a_2 + a_3 + a_4)^2 \ge 2(a_1 a_2 + a_1 a_3 + a_2 a_3 + a_2 a_4 + a_3 a_4 + a_3 a_1 + a_4 a_1 + a_4 a_2)$$

$$\Leftrightarrow a_1^2 + a_2^2 + a_3^2 + a_4^2 \ge 2a_1 a_3 + 2a_2 a_4$$

$$\Leftrightarrow (a_1 - a_3)^2 + (a_2 - a_4)^2 \ge 0.$$

Bất đẳng thức cuối cùng là hiển nhiên. Vậy (2) đúng và do đó (1) đúng với $n = 4$.

### 2. Với $n = 5$

Bất đẳng thức cần chứng minh là

$$(a_1 + a_2 + a_3 + a_4 + a_5)^2 \ge \frac{5}{2}\big[a_1(a_2 + a_3) + \dots + a_5(a_1 + a_2)\big]$$

$$\Leftrightarrow (a_1 + \dots + a_5)^2 \ge \frac{5}{4}\Big[(a_1 + \dots + a_5)^2 - (a_1^2 + \dots + a_5^2)\Big]$$

$$\Leftrightarrow 5(a_1^2 + \dots + a_5^2) \ge (a_1 + \dots + a_5)^2$$

$$\Leftrightarrow (1^2 + 1^2 + 1^2 + 1^2 + 1^2)(a_1^2 + \dots + a_5^2) \ge (a_1 + \dots + a_5)^2.$$

Đây chính là bất đẳng thức Bu-nhia-cốp-xki. Vậy (2) đúng và do đó (1) đúng với $n = 5$.

### 3. Với $n = 6$

Bất đẳng thức cần chứng minh là

$$(a_1 + \dots + a_6)^2 \ge 3\big[a_1(a_2 + a_3) + \dots + a_6(a_1 + a_2)\big]$$

Sau khi khai triển và rút gọn ta có bất đẳng thức tương đương:

$$a_1^2 + \dots + a_6^2 + 2a_1 a_4 + 2a_2 a_5 + 2a_3 a_6 \ge a_1(a_2 + a_3) + \dots + a_6(a_1 + a_2)$$

$$\Leftrightarrow \left[a_1 + a_4 - \frac{1}{2}(a_2 + a_3 + a_5 + a_6)\right]^2 + \frac{3}{4}(a_2 - a_3 + a_5 - a_6)^2 \ge 0.$$

Bất đẳng thức cuối cùng này là hiển nhiên, trường hợp $n = 6$ được chứng minh xong.

Như vậy để chứng minh bất đẳng thức Na-sơ-bit chỉ cần chứng minh bất đẳng thức (2). Vấn đề đặt ra là bất đẳng thức (2) còn đúng với $n > 6$ hay không? Mời các bạn tiếp tục suy nghĩ về vấn đề đó. Chúc các bạn đạt nhiều kết quả.

---

**L.T.S.** Sau khi nhận được bài này, tòa soạn lại nhận tiếp được hai bài nữa có cùng nội dung với bài này:

- Một bài của hai bạn học sinh ở Huế không ghi họ tên.
- Một bài của bạn *Lê Thống Nhất*, cán bộ khoa Toán trường Đại học Sư phạm Vinh.

(Ngoài ra trước đó một số bạn đã gửi bài về việc chứng minh bất đẳng thức Na-sơ-bit mở rộng đến Tòa soạn, song các cách chứng minh của các bạn đó đều có chỗ sai).

Dựa vào cách chứng minh của bạn *Lê Thống Nhất*, trong bài này chúng tôi đã thay đổi chút ít cách chứng minh cho trường hợp $n = 6$ của các tác giả cho gọn hơn.

Ngoài cách chứng minh như trên, trong trường hợp $n = 4$ hai bạn học sinh ở Huế còn đưa ra thêm một cách chứng minh khác nữa.
