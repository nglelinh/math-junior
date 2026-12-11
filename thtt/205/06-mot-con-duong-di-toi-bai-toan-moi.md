---
layout: thtt_article
title: "Một con đường đi tới bài toán mới"
slug: "06-mot-con-duong-di-toi-bai-toan-moi"
section: "Học sinh tìm tòi"
author: "Nguyễn Thái Hà"
issue: 205
month: "7"
year: 1994
magazine_pages: "14"
pages: "14"
lang: vi
permalink: /thtt/205/06-mot-con-duong-di-toi-bai-toan-moi/
---

*Nguyễn Thái Hà — Lớp 9M Trường Marie Curie — Hà Nội*

Trong công việc học tập môn toán, tôi thường đặt ra cho mình câu hỏi: từ những kiến thức đã học, có thể sáng tạo ra những bài toán mới như thế nào? Những bài toán ấy có thể đã được ai đó nghĩ ra trước tôi... nhưng điều này không quan trọng. Điều mà tôi thú vị là: qua những lần như vậy, tôi cảm thấy được hứng thú hơn trong việc học môn toán. Tôi xin dẫn ra ở bài viết này một trong những lần thú vị ấy.

Ai học lượng giác đều biết một kết quả đơn giản: với $A$ là góc bất kì thì $(\sin A + \cos A)^2 \le 2$. Nếu xét $A$ là góc trong một tam giác thì:

$$\sin A = \frac{2S}{bc} \quad \text{và} \quad \cos A = \frac{b^2 + c^2 - a^2}{2bc}.$$

Từ đó suy ra:

$$\left(\frac{2S}{bc} + \frac{b^2 + c^2 - a^2}{2bc}\right)^2 \le 2 \iff (4S + b^2 + c^2 - a^2)^2 \le 8b^2 c^2$$

$$\iff \left|4S + b^2 + c^2 - a^2\right| \le 2\sqrt{2}\, bc. \qquad (1)$$

Bất đẳng thức $(1)$ trở thành đẳng thức $\iff \sin A = \cos A \iff \widehat{A} = 45^\circ$. Nếu đổi kí hiệu $A$ cho $B$ và đổi vai trò $a$ cho $b$ thì:

$$\left|4S + a^2 - b^2 + c^2\right| \le 2\sqrt{2}\, ac. \qquad (2)$$

Từ $(1)$ và $(2)$ dẫn đến:

$$2\sqrt{2}\, c(a + b) \ge \left|4S + b^2 + c^2 - a^2\right| + \left|4S + a^2 + c^2 - b^2\right| \ge 2(4S + c^2)$$

$$\implies \sqrt{2}\, c(a + b) \ge 4S + c^2 \implies S \le \frac{c(\sqrt{2}\, a + \sqrt{2}\, b - c)}{4}.$$

Đẳng thức xảy ra $\iff$ tam giác $ABC$ là tam giác vuông cân đỉnh $C$.

Bây giờ ta lại xuất phát từ một điều đơn giản khác:

$$\sin(A + 30^\circ) \le 1 \implies \frac{\sqrt{3}}{2}\sin A + \frac{1}{2}\cos A \le 1$$

$$\implies \frac{2\sqrt{3}\, S}{bc} + \frac{b^2 + c^2 - a^2}{2bc} \le 2 \implies 4\sqrt{3}\, S + b^2 + c^2 - a^2 \le 4bc$$

$$\implies 4\sqrt{3}\, S \le 4bc + a^2 - b^2 - c^2. \qquad (3)$$

Tương tự ta có:

$$4\sqrt{3}\, S \le 4ac + b^2 - a^2 - c^2 \qquad (4)$$
và
$$4\sqrt{3}\, S \le 4ab + c^2 - a^2 - b^2. \qquad (5)$$

Cộng từng vế của $(3)$, $(4)$, $(5)$ ta có:

$$12\sqrt{3}\, S \le 4(ab + bc + ca) - a^2 - b^2 - c^2. \qquad (6)$$

Nếu lưu ý rằng $ab + bc + ca \le a^2 + b^2 + c^2$ thì từ $(6)$ ta có:

$$4\sqrt{3}\, S \le a^2 + b^2 + c^2. \qquad (7)$$

Bất đẳng thức $(7)$ đã xuất hiện ở các kì thi toán trong và ngoài nước. (Chắc các bạn đã quá quen thuộc).

Phải chăng, ngày xưa ai đó đã đi theo con đường này để đi tới bất đẳng thức $(7)$?

Bây giờ các bạn thử đoán xem: các kết quả sau đây, tôi đã đi tới theo con đường nào?

- **Kết quả I:** Nếu $A$ là góc lớn nhất trong các góc của tam giác $ABC$ thì:

  $$4\sqrt{3}\, S + a^2 - b^2 - c^2 \le 4bc.$$

- **Kết quả II:** Chứng minh rằng: trong tam giác $ABC$ bất kì luôn có:
  1. $4S \le 4bc - \sqrt{3}(b^2 + c^2 - a^2)$;
  2. $2b^2 + c^2 - a^2 + 4\sqrt{3}\, S \le 2b(\sqrt{3}\, c + a)$.

Mong nhận được thư trao đổi của các bạn.
