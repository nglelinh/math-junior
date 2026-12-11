---
layout: thtt_article
title: "Từ các đẳng thức đi đến các bất đẳng thức"
slug: "02-tu-cac-dang-thuc-di-den-cac-bat-dang-thuc"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Lê Quốc Hán"
issue: 118
month: "3–4"
year: 1981
magazine_pages: "4–5"
lang: vi
permalink: /thtt/118/02-tu-cac-dang-thuc-di-den-cac-bat-dang-thuc/
---

Trong bài nhận xét lời giải của các học sinh thi giỏi toán miền Bắc lớp mười năm 1968–1969 (báo *Toán học và Tuổi trẻ*, tháng 10 năm 1969), thầy Hoàng Tụy có nhắc nhở các bạn trẻ yêu toán rằng: các nhà toán học thường làm việc với bất đẳng thức nhiều hơn làm việc với các đẳng thức. Từ đó chúng tôi nảy ra ý nghĩ: Nếu từ một đẳng thức đã biết mà tìm ra được những bất đẳng thức tương ứng chắc chắn là một việc làm hữu ích. Công việc này thường không phải luôn luôn trôi chảy, nhưng có nhiều hứng thú và những kết quả bất ngờ.

Chẳng hạn chúng ta xuất phát từ hệ thức quen thuộc sau: *Nếu $ABCD$ là tứ giác nội tiếp thì $AB \cdot CD + DA \cdot BC = AC \cdot BD$ (hệ thức Ptôlêmê).* Liệu tồn tại bất đẳng thức tương ứng: hoặc $AB \cdot CD + DA \cdot BC \ge AC \cdot BD$ hoặc $AB \cdot CD + DA \cdot BC \le AC \cdot BD$ không? Nếu tồn tại thì bất đẳng thức nào là đúng? Để trả lời hai câu hỏi đó, ta trở lại giả thiết để hệ thức Ptôlêmê tồn tại: tứ giác $ABCD$ phải là tứ giác nội tiếp. Như vậy, nếu tồn tại bất đẳng thức thực sự tương ứng, thì trước hết $ABCD$ không phải là tứ giác nội tiếp. Giả sử câu hỏi thứ nhất được giải đáp, hơn nữa một trong hai bất đẳng thức đó thực hiện được, ta sẽ trả lời câu hỏi thứ hai. Muốn vậy, ta xét trường hợp đặc biệt: $AB = BC = CD = DA = a$; $\widehat{BAD} = 60^\circ \Rightarrow BD = a$; $AC = a\sqrt{3}$. Khi đó $AC \cdot BD = a^2\sqrt{3} < 2a^2 = a^2 + a^2 = AB \cdot CD + DA \cdot BC$, do đó chỉ còn xét khả năng xảy ra của bất đẳng thức:

$$AB \cdot CD + DA \cdot BC \ge AC \cdot BD.$$

Ta chứng minh tính đúng đắn của bất đẳng thức này: từ $A$ và $B$ ta kẻ các tia $Ax$ và $By$ sao cho $\widehat{xAB} = \widehat{DAC}$, $\widehat{yBA} = \widehat{ACD}$. Giả sử $Ax$ và $By$ cắt nhau tại $E$ (bạn hãy vẽ hình lấy!). Khi đó tam giác $ABE$ đồng dạng với tam giác $ACD$:

$$\frac{AB}{AC} = \frac{BE}{CD} = \frac{AE}{AD} \tag{1}$$

và $\widehat{BAC} = \widehat{EAD} \Rightarrow \triangle AED \sim \triangle ABC \Rightarrow \frac{AD}{AC} = \frac{ED}{BC} \Rightarrow$

$$AD \cdot BC = AC \cdot ED. \tag{2}$$

Nhưng từ $(1) \Rightarrow$

$$AB \cdot CD = AC \cdot BE. \tag{3}$$

Cộng từng vế $(2)$ và $(3)$ ta có:

$$AB \cdot CD + AD \cdot BC = AC(BE + ED) \ge AC \cdot BD.$$

Như vậy, với mọi tứ giác $ABCD$ tùy ý, ta đều có $AB \cdot CD + AD \cdot BC \ge AC \cdot BD$. Bất đẳng thức này cũng được gọi là **bất đẳng thức Ptôlêmê**.

Nếu bạn đã biết một số kiến thức sơ đẳng về hình học cao cấp, hẳn bạn sẽ vô cùng thú vị khi biết rằng: bất đẳng thức Ptôlêmê cũng đúng trong không gian $n$ chiều (Bài toán chúng ta vừa xét ứng với $n = 2$). Nói riêng ra, với $n = 3$, ta có: *«Với mọi tứ diện $ABCD$ tùy ý, ta đều có $AB \cdot CD + AD \cdot BC \ge AC \cdot BD$»*, mà phép chứng minh nó không phải là quá dễ dàng (!).

Trở lại trường hợp tổng quát, ta thấy rằng nếu dùng công cụ tọa độ, ta có thể chuyển bất đẳng thức Ptôlêmê về dạng đại số. Để tiện theo dõi, xin nhắc bạn rằng: mỗi điểm $A$ trong không gian $n$ chiều có thể đặt tương ứng với bộ $n$ số thực $(a_1, a_2, \dots, a_n)$ gọi là tọa độ của $A$ và viết $A = (a_1, a_2, \dots, a_n)$. Nếu $A = (a_1, \dots, a_n)$ và $B = (b_1, b_2, \dots, b_n)$ thì khoảng cách $AB$ sẽ là $\left[\sum_{i=1}^n (a_i - b_i)^2\right]^{1/2}$. Như vậy, bất đẳng thức Ptôlêmê có thể viết dưới dạng sau:

$$\left[\sum_{i=1}^n (a_i - b_i)^2 \cdot \sum_{i=1}^n (c_i - d_i)^2\right]^{1/2} + \left[\sum_{i=1}^n (a_i - d_i)^2 \cdot \sum_{i=1}^n (b_i - c_i)^2\right]^{1/2} \ge \left[\sum_{i=1}^n (a_i - c_i)^2 \cdot \sum_{i=1}^n (b_i - d_i)^2\right]^{1/2}. \tag{4}$$

Tính chân thực của bất đẳng thức $(4)$ đã được chứng minh bằng công cụ của hình học cao cấp. Liệu bạn có thể chỉ dùng các kiến thức của toán học sơ cấp chứng minh được bất đẳng thức $(4)$ không? Nếu được, thì bạn đã tự mình vượt mình rồi đó (!). Xin chân thành chúc mừng bạn.

Thế là từ hệ thức Ptôlêmê, ta đã thu được bất đẳng thức Ptôlêmê và cho nó một dạng đại số đẹp mắt. Trong trường hợp riêng, khi $AB = BC = CA$, ta còn thu được kết quả thú vị sau đây:

*«Nếu $M$ là một điểm tùy ý trong mặt phẳng của tam giác đều $ABC$ thì $MA + MB \ge MC$»*

mà có một lần báo *Toán học và Tuổi trẻ* đã trình bày với lời giải không đến nỗi đơn giản lắm.

Thí dụ của chúng ta không phải là quá đặc biệt. Thực ra, bạn hoặc tôi đã biết bao lần (mặc dù không để ý) từ nhiều hệ thức trong tam giác đều đi tới các bất đẳng thức trong tam giác tùy ý, từ các hằng đẳng thức đáng nhớ đi đến các bất đẳng thức đại số hay lượng giác... Nếu bạn không tin, thì hãy bắt tay vào việc giải các bài tập sau đây. Sau khi giải quyết xong, hẳn bạn sẽ hiểu sâu sắc hơn dụng ý của người viết bài báo này.

1. Bất đẳng thức nào có thể thu được từ hệ thức $a^2 = b^2 + c^2$ của tam giác vuông $ABC$?

2. Xuất phát từ một trong các hệ thức sau đây của tam giác đều (cạnh $a = b = c$; đường cao $h_a = h_b = h_c = h, \dots$), suy ra các bất đẳng thức tương ứng trong tam giác bất kỳ:
   - a) $3a^2 = 9R^2$
   - b) $3h = 9r$
   - c) $R = 2r$.

3. Từ hằng đẳng thức $a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca)$, tìm điều kiện ắt có và đủ để trung bình cộng của ba số không bé hơn trung bình nhân của chúng (Định lý Cô-si chỉ cho điều kiện đủ là các số đó không âm).

4. Bất đẳng thức nào ứng với đồng nhất thức Lagrăng – Cô-si nổi tiếng:

$$\sum_{i=1}^n a_i^2 \cdot \sum_{i=1}^n b_i^2 - \sum_{1 \le i < k \le n} (a_i b_k - a_k b_i)^2 = \left(\sum_{i=1}^n a_i b_i\right)^2 ?$$

5. Hãy tìm những cặp hệ thức và bất đẳng thức tương ứng có thể có.
