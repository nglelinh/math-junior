---
layout: thtt_article
title: "Suy nghĩ táo bạo của Ơ-le"
slug: "02-suy-nghi-tao-bao-cua-o-le"
section: "Tìm hiểu sâu thêm"
author: "Lê Quốc Hán"
issue: 166
month: "5–6"
year: 1989
magazine_pages: "4–5"
lang: vi
permalink: /thtt/166/02-suy-nghi-tao-bao-cua-o-le/
---

Các bạn đã, đang và sẽ làm quen với các phát minh của nhà toán học vĩ đại Lêôna Ơ-le (1707 – 1783): «Đường thẳng Ơ-le», «Hằng số Ơ-le», «Đường tròn chín điểm Ơ-le», «Hệ thức Ơ-le»... Thật khó mà tìm được một lĩnh vực nào của toán học ở thế kỷ thứ 18 mà không có những cống hiến xuất sắc của ông. Tuy nhiên, khác với hầu hết các nhà toán học, Ơ-le còn để lại những trang hồi ký sinh động về quá trình phát minh của mình, làm bài học quý báu cho các thế hệ sau. Ở đây, chúng tôi xin trình bày lại một vài trang hồi ký đó, mong giúp các bạn phần nào trong việc tìm tòi, sáng tạo toán học.

Iacôp Bécnuli, nhà toán học Thụy Sĩ (1654 – 1705), người cùng thời với Niutơn và Lépnít, đã phát minh ra tổng của nhiều chuỗi vô hạn, nhưng ông không tìm ra được tổng của chuỗi các nghịch đảo của các bình phương:

$$1 + \frac{1}{4} + \frac{1}{9} + \frac{1}{16} + \dots$$

Ông viết: «Cho đến nay, tôi đã cố gắng nhiều nhưng vẫn không tìm ra. Ai tìm được và cho biết thì tôi xin cảm ơn vô cùng».

Ơ-le, học trò của Iôgan Bécnuli (em trai của Iacôp Bécnuli) đã chú ý đến bài toán đó. Sau một quá trình tìm tòi, suy nghĩ, ông đã đi đến kết quả sau:

$$1 + \frac{1}{4} + \frac{1}{9} + \frac{1}{16} + \dots = \frac{\pi^2}{6}. \tag{1}$$

Sau đây là quá trình phát minh của ông. Trước hết, ta biết rằng, nếu phương trình

$$a_0 + a_1 x + \dots + a_n x^n = 0$$

có $n$ nghiệm phân biệt $\alpha_1, \alpha_2, \dots, \alpha_n$ thì

$$a_0 + a_1 x + \dots + a_n x^n = a_n (x - \alpha_1)(x - \alpha_2)\dots(x - \alpha_n)$$

nên $a_{n-1} = -a_n (\alpha_1 + \alpha_2 + \dots + \alpha_n)$.

Nếu $\alpha_1, \alpha_2, \dots, \alpha_n$ đều khác không thì

$$a_0 + a_1 x + \dots + a_n x^n = a_0 \left(1 - \frac{x}{\alpha_1}\right)\left(1 - \frac{x}{\alpha_2}\right)\dots\left(1 - \frac{x}{\alpha_n}\right)$$

nên

$$a_1 = -a_0 \left(\frac{1}{\alpha_1} + \frac{1}{\alpha_2} + \dots + \frac{1}{\alpha_n}\right).$$

Nếu $\beta_1, -\beta_1, \beta_2, -\beta_2, \dots, \beta_n, -\beta_n$ là $2n$ nghiệm phân biệt (khác không) của phương trình:

$$b_0 - b_1 x^2 + b_2 x^4 - \dots + (-1)^n b_n x^{2n} = 0$$

thì

$$b_0 - b_1 x^2 + b_2 x^4 - \dots + (-1)^n b_n x^{2n} = b_0 \left(1 - \frac{x^2}{\beta_1^2}\right)\dots\left(1 - \frac{x^2}{\beta_n^2}\right)$$

nên

$$b_1 = b_0 \left(\frac{1}{\beta_1^2} + \frac{1}{\beta_2^2} + \dots + \frac{1}{\beta_n^2}\right).$$

Ơ-le xét phương trình $\sin x = 0$, hay

$$\frac{x}{1} - \frac{x^3}{1 \cdot 2 \cdot 3} + \frac{x^5}{1 \cdot 2 \cdot 3 \cdot 4 \cdot 5} - \frac{x^7}{1 \cdot 2 \cdot 3 \cdots 7} + \dots = 0.$$

Vế trái có vô số số hạng, nó có bậc «vô tận», vì vậy — Ơ-le nói — không nên ngạc nhiên rằng nó có vô số nghiệm: $0, \pi, -\pi, 2\pi, -2\pi, 3\pi, -3\pi, \dots$. Ơ-le bỏ nghiệm $0$ đi, ông chia $2$ vế của phương trình cho $x$, thừa số bậc nhất ứng với nghiệm $0$, và có phương trình sau đây:

$$1 - \frac{x^2}{2 \cdot 3} + \frac{x^4}{2 \cdot 3 \cdot 4 \cdot 5} - \frac{x^6}{2 \cdot 3 \cdots 7} + \dots = 0$$

với các nghiệm $\pi, -\pi, 2\pi, -2\pi, 3\pi, -3\pi, \dots$. Và bằng phương pháp tương tự, Ơ-le đã đi đến một kết luận táo bạo:

$$\frac{\sin x}{x} = 1 - \frac{x^2}{2 \cdot 3} + \frac{x^4}{2 \cdot 3 \cdot 4 \cdot 5} - \frac{x^6}{2 \cdot 3 \cdot 4 \cdots 7} + \dots = \left(1 - \frac{x^2}{\pi^2}\right)\left(1 - \frac{x^2}{4\pi^2}\right)\left(1 - \frac{x^2}{9\pi^2}\right)\dots$$

Do đó:

$$\frac{1}{2 \cdot 3} = \frac{1}{\pi^2} + \frac{1}{4\pi^2} + \frac{1}{9\pi^2} + \dots,$$

suy ra:

$$1 + \frac{1}{4} + \frac{1}{9} + \dots = \frac{\pi^2}{6}.$$

Ơ-le biết rất rõ rằng kết luận của mình rất táo bạo (Dùng một quy tắc của phương trình đại số cho một phương trình không đại số!), nên vẫn nghi ngờ về kết quả của mình. Các bạn ông, những nhà toán học sau những phút khâm phục và kinh ngạc đầu tiên khi được ông thông báo kết quả đó, cũng đã kịp trấn tĩnh lại và đưa ra nhiều ý kiến phản đối.

Tuy nhiên, Ơ-le vẫn có những cơ sở để tin vào phát minh của mình. Ông tiếp tục suy nghĩ và gần mười năm sau, đã đưa ra một chứng minh mới hoàn toàn chặt chẽ, hợp lôgic. Trên cơ sở đó, ông đã tìm ra một phương pháp độc đáo, cho phép tính tổng của nhiều chuỗi khác. Và kết quả mà ông đã đưa ra được công nhận là đúng. Bây giờ, các bạn hãy sử dụng phương pháp mà Ơ-le đã đưa ra đầu tiên, để tìm tổng các chuỗi:

$$S_1 = 1 - \frac{1}{3} + \frac{1}{5} - \frac{1}{7} + \frac{1}{9} - \frac{1}{11} + \dots \quad \text{(chuỗi Lép-nít)}$$

$$S_2 = 1 + \frac{1}{16} + \frac{1}{81} + \frac{1}{256} + \frac{1}{625} + \dots$$

và chứng minh chặt chẽ các kết quả đó, nếu có thể.

*(Đáp số: $S_1 = \dfrac{\pi}{4}$ (xét phương trình $1 - \sin x = 0$); $S_2 = \dfrac{\pi^4}{90}$ (xét phương trình $\dfrac{\sin x}{x} = 0$ và chú ý đến hệ số bậc bốn)).*
