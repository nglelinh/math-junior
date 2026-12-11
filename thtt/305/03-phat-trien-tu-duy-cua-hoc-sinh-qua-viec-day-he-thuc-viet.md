---
layout: thtt_article
title: "Phát triển tư duy của học sinh qua việc dạy hệ thức Vi-ét"
slug: "03-phat-trien-tu-duy-cua-hoc-sinh-qua-viec-day-he-thuc-viet"
section: "Diễn đàn dạy và học toán"
author: "Nguyễn Thị Bính (GV THCS Trưng Vương)"
issue: 305
month: "11"
year: 2002
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/305/03-phat-trien-tu-duy-cua-hoc-sinh-qua-viec-day-he-thuc-viet/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Ở cấp Trung học cơ sở học sinh bắt đầu bộc lộ khả năng tư duy và phát triển tư duy lôgic. Do đó ở các lớp cuối cấp THCS cần chú ý phát triển tư duy cho học sinh, một phẩm chất cần thiết của người lao động sáng tạo sau này. Bài báo này muốn từ các vấn đề đơn giản trong SGK đi đến các bài toán và vấn đề phức tạp hơn thông qua suy luận, qua đó học sinh hiểu sâu sắc hơn những điều đã biết về hệ thức Vi-ét.

### 1. Tiếp cận một số vấn đề lí thuyết

Trước hết, ta cho học sinh tiếp cận với một số vấn đề lí thuyết. Điều học sinh đã biết là:
$$x_1 + x_2 = -\frac{b}{a}; \quad x_1 x_2 = \frac{c}{a},$$
trong đó $x_1, x_2$ là hai nghiệm của phương trình $ax^2 + bx + c = 0 \;(a \ne 0)\; (*)$.

Một câu hỏi tự nhiên được đặt ra: Điều kiện để phương trình bậc 2 có hai nghiệm cùng dấu là gì? Chúng ta phân tích cho học sinh: điều kiện trên bao gồm 2 yêu cầu *(có hai nghiệm và hai nghiệm đó cùng dấu)*. Học sinh sẽ tự tìm được điều kiện là:
$$\begin{cases} \Delta \ge 0 \\ \dfrac{c}{a} > 0. \end{cases}$$

Tương tự là câu hỏi: có hai nghiệm cùng dương. Vậy điều kiện này gồm mấy yêu cầu? Lúc này học sinh có thể tự phân tích câu và được:

Có hai nghiệm / cùng / dương (tức là 3 yêu cầu) dẫn đến $(*)$ có 2 nghiệm cùng dương:
$$\iff \begin{cases} \Delta \ge 0 \\ \dfrac{c}{a} > 0 \\ -\dfrac{b}{a} > 0. \end{cases}$$

Tương tự: $(*)$ có 2 nghiệm / cùng / âm
$$\iff \Delta \ge 0;\; \frac{c}{a} > 0;\; -\frac{b}{a} < 0.$$

Thực tế giảng dạy cho thấy, chỉ với việc xây dựng lí thuyết như trên, chúng ta cũng đã giúp học sinh phát triển óc suy luận, để từ cái đã biết đi tìm cái chưa biết. Tuy nhiên, việc phát triển tư duy, sự linh hoạt của học sinh thực sự nằm ở phần bài tập.

### 2. Phát triển tư duy của học sinh thông qua bài tập

**Bài toán 1.** *Cho biểu thức*
$$A = \left(1 - \frac{\sqrt{x}}{\sqrt{x} + 1}\right) : \left(\frac{\sqrt{x} + 3}{\sqrt{x} - 2} + \frac{\sqrt{x} + 2}{3 - \sqrt{x}} + \frac{\sqrt{x} + 2}{x - 5\sqrt{x} + 6}\right).$$
*Tìm các số $m$ để có giá trị của $x$ thỏa mãn:*
$$A(\sqrt{x} + 1) = m(x + 1) - 2.$$

**Hướng dẫn.** Sau khi rút gọn, ta có:
$$A = \frac{\sqrt{x} - 2}{\sqrt{x} + 1} \quad \text{với TXĐ: } x \ge 0,\; x \ne 4 \text{ và } x \ne 9.$$

Như vậy $A(\sqrt{x} + 1) = m(x + 1) - 2 \iff mx - \sqrt{x} + m = 0 \qquad (1)$.

Đặt $\sqrt{x} = t \;(t \ge 0,\; t \ne 2,\; t \ne 3)$ ta có phương trình:
$$mt^2 - t + m = 0 \qquad (2).$$

Bây giờ yêu cầu của bài toán trở thành như thế nào? Đa số học sinh chỉ nghĩ rằng để phương trình $(1)$ có nghiệm thì phương trình $(2)$ phải có nghiệm. Giáo viên sẽ tận dụng chỗ này, đưa ra những câu hỏi hợp lí như: Thế nếu cả 2 nghiệm của phương trình $(2)$ đều âm thì sao? Phương trình $ax^2 + bx + c = 0$ có ít nhất 1 nghiệm không âm khi nào? Đến đây với lí thuyết cơ bản mà giáo viên đã đưa ra cho học sinh, các em sẽ tổng hợp được rằng:

- *Trường hợp 1.* Chỉ có 1 nghiệm không âm $\iff ac \le 0$ (có dấu $=$ là do "không âm").
- *Trường hợp 2.* Cả hai nghiệm cùng không âm: $\Delta \ge 0;\; \dfrac{c}{a} \ge 0;\; -\dfrac{b}{a} \ge 0$.

Lúc đó bài toán sẽ được học sinh giải như sau:
- Nếu $m = 0$ thì $(2)$ có nghiệm $t = 0$.
- Nếu $m \ne 0$ thì $ac = m^2 > 0 \Rightarrow$ không xảy ra trường hợp 1.
  - $\Delta = 1 - 4m^2 \ge 0 \iff -\dfrac{1}{2} \le m \le \dfrac{1}{2}$.
  - $-\dfrac{b}{a} = \dfrac{1}{m} \ge 0 \iff m > 0$.

Như vậy với $0 \le m \le \dfrac{1}{2}$ thì $(2)$ có ít nhất 1 nghiệm không âm.

Bài toán đến đây chưa kết thúc. Vì nếu như phương trình $(2)$ có nghiệm không âm nhưng nghiệm đó lại đúng bằng $2$ hoặc $3$ thì lại không được. Về nguyên tắc, học sinh sẽ tính $t_1, t_2$ rồi đặt chúng bằng $2$, bằng $3$ để tìm ra điều kiện của $m$. Tuy nhiên việc giải các phương trình đó thường là dài dòng, phức tạp.

Ở bài tập này ta thấy $t_1 \cdot t_2 = \dfrac{c}{a} = \dfrac{m}{m} = 1$ (với $m \ne 0$; $m = 0$ thì $t = 0 \ne 2$ và $3$) nên nếu $t_1 = 2$ thì $t_2 = \dfrac{1}{2} \ne 2$ và $3$, nếu $t_1 = 3$ thì $t_2 = \dfrac{1}{3} \ne 2$ và $3$. Như vậy PT $(2)$ luôn có ít nhất 1 nghiệm khác $2$ và $3$ với mọi $m$ thỏa mãn $0 \le m \le \dfrac{1}{2}$.

---

**Bài toán 2.** *Xác định các giá trị của $m$ để có số $x < 0$ sao cho*
$$m = \frac{x(1 - x^2)^2}{1 + x^2} : \left[\left(\frac{1 - x^3}{1 - x} + x\right)\left(\frac{1 + x^3}{1 + x} - x\right)\right].$$

**Hướng dẫn.** Đặt vế phải bằng $B$. Rút gọn được $B = \dfrac{x}{1 + x^2}$ với TXĐ: $x \ne \pm 1$; $B = m \iff \dfrac{x}{1 + x^2} = m \iff mx^2 - x + m = 0 \;(2)$. Đây chính là PT $(2)$ của BT1.

- Nếu $m = 0 \Rightarrow x = 0$ không thỏa mãn điều kiện $x < 0$.
- Nếu $m \ne 0$; $\dfrac{c}{a} = 1 > 0 \Rightarrow$ không xảy ra trường hợp 2 nghiệm trái dấu.

Vậy để có nghiệm âm thì 2 nghiệm đều phải âm, dẫn đến điều kiện:
$$\Delta \ge 0,\; \frac{c}{a} > 0,\; -\frac{b}{a} < 0 \iff -\frac{1}{2} \le m < 0.$$

Thêm nữa $x \ne -1$ khi nào? Những học sinh thông minh sẽ chọn được cách làm tối ưu cho trường hợp này, đó là $a - b + c \ne 0 \iff m + 1 + m \ne 0 \iff m \ne -\dfrac{1}{2}$. Tóm lại: $-\dfrac{1}{2} < m < 0$.

Sau đây là bài tập ở mức độ phức tạp hơn mà tôi đã ra cho học sinh trong quá trình giảng dạy.

---

**Bài toán 3.** *Tìm $m$ để có $x$ sao cho*
$$m = \sqrt{x} - \frac{\sqrt{4x} - 9}{x - 5\sqrt{x} + 6} - \frac{2\sqrt{x} + 1}{3 - \sqrt{x}} - \frac{\sqrt{x} + 3}{\sqrt{x} - 2}.$$

**Hướng dẫn.** Đặt
$$D = \frac{\sqrt{4x} - 9}{x - 5\sqrt{x} + 6} + \frac{2\sqrt{x} + 1}{3 - \sqrt{x}} + \frac{\sqrt{x} + 3}{\sqrt{x} - 2}.$$
Ta rút gọn được $D = \dfrac{\sqrt{x} + 1}{\sqrt{x} - 3}$ với TXĐ $x \ge 0$; $x \ne 4$; $x \ne 9$.

$D = \sqrt{x} - m \iff x - (m + 4)\sqrt{x} + 3m - 1 = 0 \qquad (3)$.

Đặt $\sqrt{x} = t$ ta có $t^2 - (m + 4)t + 3m - 1 = 0 \qquad (4)$.

PT $(3)$ có nghiệm thuộc TXĐ $\iff$ PT $(4)$ có ít nhất 1 nghiệm không âm khác $2$ và $3$.

- *Trường hợp 1:* $ac \le 0 \iff 3m - 1 \le 0 \iff m \le \dfrac{1}{3} \qquad (*)$.
- *Trường hợp 2:* $\Delta \ge 0;\; \dfrac{c}{a} \ge 0;\; -\dfrac{b}{a} \ge 0$
$$\iff \begin{cases} (m - 2)^2 + 16 \ge 0 \\ 3m - 1 \ge 0 \\ m + 4 \ge 0 \end{cases} \iff m \ge \frac{1}{3} \qquad (**).$$

Xét $t_1 = \dfrac{m + 4 + \sqrt{\Delta}}{2}$ (ở trường hợp 1, đây cũng là nghiệm không âm của phương trình).

- $t_1 = 2 \iff m + \sqrt{\Delta} = 0 \iff \sqrt{\Delta} = -m \quad (a)$
  - Nếu $m \ge 0 \Rightarrow$ PT $(4)$ vô nghiệm *(tức $(a)$ vô nghiệm)*.
  - Nếu $m < 0 \Rightarrow$ Từ $(a) \Rightarrow m = 5$ không thuộc khoảng đang xét.
- $t_1 = 3 \iff \sqrt{\Delta} = 2 - m \quad (b)$
  - Nếu $m \ge 2 \Rightarrow (b)$ vô nghiệm.
  - Nếu $m < 2 \Rightarrow (b) \iff (m - 2)^2 + 16 = (2 - m)^2 \iff 16 = 0$ vô lí.

Như vậy $t_1$ luôn khác $2$ và $3$ $(***)$.

Từ $(*), (**), (***) \Rightarrow$ với mọi $m$, luôn có $x$ thỏa mãn $B = \sqrt{x} - m$ (tức $D = \sqrt{x} - m$).

Chúng ta còn có thể khai thác hệ thức Vi-ét vào giải quyết những bài toán về đồ thị. Điều này chúng tôi cũng đã có dịp nhắc đến trong một phần bài báo *Những bài toán về đường cong phụ thuộc tham số* đăng trên báo "Toán học và Tuổi trẻ" số 191 tháng 5 năm 1993.

Chúng ta còn có thể phát huy tác dụng hơn nữa của những bài tập này nếu kết hợp thêm phương pháp "Bài toán mở" mà chúng tôi đã nói đến trong bài báo "Học mà vui - Vui mà học" in trong báo *Tự học* số 13 tháng 12 năm 2000.
