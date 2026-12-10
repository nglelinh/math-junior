---
layout: thtt_article
title: "Về việc so sánh một số với nghiệm của tam thức bậc hai"
slug: "02-so-sanh-mot-so-voi-nghiem-tam-thuc-bac-hai"
section: "Bài viết chuyên đề"
author: "Phan Đức Chính"
issue: 136
month: "3–4"
year: 1984
magazine_pages: "3–4"
lang: vi
permalink: /thtt/136/02-so-sanh-mot-so-voi-nghiem-tam-thuc-bac-hai/
---

Ở lớp 8 (hệ 10 năm), sau khi học các hệ thức Vi-ét, có đưa ra áp dụng: xét dấu các nghiệm của phương trình bậc hai. Tuyệt đại đa số học sinh đều biết vận dụng các kiến thức ấy trong bài tập.

Ở lớp 10 (hệ 10 năm), có đề mục «Định lý đảo về dấu của tam thức bậc hai». Trong chương trình nâng cao để ôn thi vào đại học và cao đẳng, có yêu cầu: «So sánh một số với các nghiệm của tam thức bậc hai».

Vì lẽ đó, những năm gần đây, ở nhiều trường, học sinh được học và làm bài tập về so sánh... Xét về mặt lý thuyết, từ «định lý đảo» sang việc «so sánh», chỉ là bước nhỏ, một học sinh giỏi hoàn toàn có khả năng tự suy ra các thủ tục phải làm trong việc so sánh, một khi đã nắm vững định lý đảo. Nhưng vấn đề là ở chỗ bài tập.

Người ta đưa ra nhiều loại, nhiều kiểu bài toán, tựu trung thuộc các nội dung đại loại như sau: «Tìm điều kiện đối với tham số để một phương trình bậc hai đã cho:

- có cả hai nghiệm lớn hơn $\alpha$;
- có ít nhất một nghiệm lớn hơn $\alpha$;
- có cả hai nghiệm lớn hơn $\alpha$ và nhỏ hơn $\beta$;
- có ít nhất một nghiệm lớn hơn $\alpha$ và nhỏ hơn $\beta$; ...»

và đã đúc kết thuật toán để xử lý mỗi loại bài toán trên. Song các thuật toán ấy đòi hỏi giải hệ gồm nhiều bất phương trình, thường phải lập bảng, và vấn đề rất rắc rối nếu là bài toán so sánh hai số với các nghiệm. Tôi thấy rằng thật ra chỉ dùng các hệ thức Vi-ét là đủ, hoặc dùng phương pháp đồ thị. Nói cho vui, tôi có cảm tưởng ở đây có tình trạng «mang dao mổ trâu để giết gà»!

Thật vậy, bằng cách chuyển dịch ẩn số, bài toán so sánh các nghiệm với số $\alpha$ đưa về bài toán so sánh các nghiệm với số $0$, tức là xét dấu các nghiệm. Vấn đề là ở chỗ: hoặc so sánh trực tiếp với số $\alpha$, hoặc làm phép chuyển dịch ẩn số,..., cần cân nhắc cách nào đơn giản hơn. Điều này phụ thuộc vào bài toán đang xét.

Trong 3 ví dụ dưới đây, hai ví dụ đầu tôi bắt gặp trên báo *Toán học và tuổi trẻ* này. Ở đây tôi muốn trao đổi với bạn đọc: *Không nên đưa ra cách giải quá cầu kỳ, không nên quá lạm dụng thuật toán so sánh.*

---

**Ví dụ 1.** *Xác định $y$ để phương trình*

$$(y + 1)X^2 - 2(y + 2)X + 2y = 0$$

*có ít nhất một nghiệm $X \ge 1$.*

*Giải.* Đặt $X = 1 + x$, phương trình trên trở thành

$$(y + 1)x^2 - 2x + (y - 3) = 0, \tag{1}$$

vậy ta cần xác định $y$ để $(1)$ có ít nhất một nghiệm $x \ge 0$.

Nếu $y = -1$, thì $(1)$ trở thành $-2x - 4 = 0$, có nghiệm $x = -2$, vậy giá trị $y = -1$ bị loại.

Nếu $y \neq -1$, thì $(1)$ là một phương trình bậc hai, nó có nghiệm khi

$$\Delta' = 1 - (y + 1)(y - 3) = -y^2 + 2y + 4 \ge 0$$

hay (với $y \neq -1$)

$$1 - \sqrt{5} \le y \le 1 + \sqrt{5}.$$

Khi đó xét $S = \dfrac{2}{y + 1}$.

a) Nếu $S > 0$, tức là nếu $y > -1$, thì phương trình có ít nhất một nghiệm dương (vì nếu cả hai nghiệm $\le 0$ thì $S \le 0$);

b) Nếu $S < 0$, tức là nếu $y < -1$, thì

$$P = \frac{y - 3}{y + 1} > 0,$$

vậy cả hai nghiệm đều âm, không thỏa mãn điều kiện của bài toán.

Thành thử đáp số là: $-1 < y \le 1 + \sqrt{5}$.

---

**Ví dụ 2.** *Tìm $S$ để phương trình*

$$2x^2 - 3x + \frac{3}{S + 2} = 0$$

*có cả hai nghiệm $x_1, x_2$ với $0 \le x_i \le 1$ ($i = 1, 2$).*

*Giải.* Viết phương trình đã cho dưới dạng

$$2x^2 - 3x = -\frac{3}{S + 2},$$

ta thấy bài toán quy về việc tìm $S$ để đường thẳng $y = -\dfrac{3}{S + 2}$ cắt parabol $y = 2x^2 - 3x$ tại hai điểm với hoành độ $0 \le x_1 \le 1,\; 0 \le x_2 \le 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/136/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2: Đồ thị parabol y = 2x^2 - 3x trên đoạn [0, 1]">
  <figcaption>Hình 2</figcaption>
</figure>

Đồ thị trên hình vẽ cho thấy rằng

$$-\frac{9}{8} \le -\frac{3}{S + 2} \le -1$$

tức là $2/3 \le S \le 1$.

---

**Ví dụ 3.** *Tìm $m$ để phương trình*

$$mx^2 + 3x - m + 1 = 0$$

*có ít nhất một nghiệm $x$ với $0 \le x \le 1$.*

*Giải.* Viết phương trình đã cho dưới dạng

$$-\frac{3x + 1}{x^2 - 1} = m$$

thì bài toán có dạng tương tự với bài toán trong ví dụ 2. Xét hàm $y = -\dfrac{3x + 1}{x^2 - 1}$; nó có đạo hàm

$$y' = \frac{3x^2 + 2x + 3}{(x^2 - 1)^2} > 0,$$

vậy nó có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/136/figures/fig-02-bbt.svg' | relative_url }}" alt="Bảng biến thiên hàm số y = -(3x+1)/(x^2-1)">
  <figcaption>Bảng biến thiên của $y = -\dfrac{3x + 1}{x^2 - 1}$</figcaption>
</figure>

(thật ra chỉ cần lập bảng biến thiên với $0 \le x \le 1$). Từ bảng biến thiên này (xét các giá trị của $y$ với $0 \le x < 1$), ta suy ra kết quả phải tìm: $m \ge 1$.
