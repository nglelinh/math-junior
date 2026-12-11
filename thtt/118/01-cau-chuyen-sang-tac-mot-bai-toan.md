---
layout: thtt_article
title: "Câu chuyện sáng tác một bài toán"
slug: "01-cau-chuyen-sang-tac-mot-bai-toan"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Phan Đức Chính"
issue: 118
month: "3–4"
year: 1981
magazine_pages: "1–4"
lang: vi
permalink: /thtt/118/01-cau-chuyen-sang-tac-mot-bai-toan/
---

Trong mục «Đề ra kỳ này» báo *Toán học và Tuổi trẻ* đăng các đề toán do các bạn yêu toán từ xa gần gửi đến, phần lớn là những sáng tác. Tuy vậy có nhiều bạn học sinh yêu toán mới chỉ nghĩ việc giải toán, ít nghĩ đến việc sáng tác những đề toán mới. Các bạn ấy đặt câu hỏi: làm thế nào để tìm ra những đề toán mới, những đề hay?

Cũng vì mục đích trả lời cho câu hỏi ấy và những câu hỏi tương tự mà cách đây mấy chục năm, nhà toán học Polya đã viết các cuốn sách nổi tiếng (đã có dịch ra tiếng Việt): *«Giải một bài toán như thế nào?»*, *«Suy luận và suy nghĩ có lý»*, *«Sáng tạo toán học»*...

Thực tế việc sáng tác được một đề toán mới có thể coi là một sáng tạo toán học nho nhỏ, và từ những bước đi ban đầu nho nhỏ, dần dần người ta có thể tiến đến những bước đi khổng lồ. Sáng tác được một đề toán mới thường là do sự gợi ý của một vấn đề, của một bài toán cũ khi thay đổi hoàn cảnh, thay đổi các điều kiện của nó. Điều quyết định là ở chỗ: suy nghĩ sâu sắc để hiểu sâu sắc khía cạnh đang quan tâm của vấn đề. Cần công nhận rằng mười lần, trăm lần suy nghĩ, lật đi lật lại các khía cạnh của một vấn đề, may ra mới có một lần thành công. Nhưng làm thế nào có thể đi đến thành công nếu không chịu bỏ ra sức lao động cần thiết?

Lâu lâu tôi cũng có tìm ra được một đề toán mới. Tôi xin kể với các bạn về một lần tìm ra được như vậy. Lần ấy tình cờ tôi gặp bài toán sau:

**Bài toán 1.** *Ba số dương $a, b, c$ có tích $abc \ge 1$. Chứng minh rằng:*

$$a^3 + b^3 + c^3 \le a^4 + b^4 + c^4. \tag{1}$$

Đề toán đơn giản và hấp dẫn người ta giải. Bị lôi cuốn bởi cái «mồi» ấy, tôi cũng lao vào giải. Tôi nghĩ rằng ở đây có lẽ dùng được bất đẳng thức Côsi–Bunhiakôpxki:

$$(a^3 + b^3 + c^3)^2 = (a^2 \cdot a + b^2 \cdot b + c^2 \cdot c)^2 \le (a^4 + b^4 + c^4)(a^2 + b^2 + c^2).$$

Như vậy ta sẽ có $(1)$ nếu chứng tỏ được rằng:

$$a^2 + b^2 + c^2 \le a^3 + b^3 + c^3. \tag{2}$$

Để chứng minh $(2)$, tôi lại lập luận như trên:

$$(a^2 + b^2 + c^2)^2 = (a^{3/2} \cdot a^{1/2} + b^{3/2} \cdot b^{1/2} + c^{3/2} \cdot c^{1/2})^2 \le (a^3 + b^3 + c^3)(a + b + c),$$

như vậy ta sẽ có $(2)$ nếu chứng tỏ được rằng:

$$a + b + c \le a^2 + b^2 + c^2. \tag{3}$$

Nhưng

$$(a + b + c)^2 = (a \cdot 1 + b \cdot 1 + c \cdot 1)^2 \le 3(a^2 + b^2 + c^2),$$

như vậy ta sẽ có $(3)$ nếu ta có:

$$3 \le a + b + c. \tag{4}$$

Bất đẳng thức $(4)$ đúng do bất đẳng thức Côsi:

$$a + b + c \ge 3\sqrt[3]{abc} \ge 3.$$

Suy nghĩ về quá trình giải ở trên, tôi thấy tác giả bài toán 1 có «ẩn ý»: chỉ đưa ra bất đẳng thức $(1)$ chứ không đưa ra loạt bất đẳng thức

$$a + b + c \le a^2 + b^2 + c^2 \le a^3 + b^3 + c^3 \le a^4 + b^4 + c^4.$$

Đồng thời tôi thấy rằng có thể đẩy loạt bất đẳng thức trên xa hơn: đó là với mọi số tự nhiên $m$,

$$a^m + b^m + c^m \le a^{m+1} + b^{m+1} + c^{m+1};$$

hơn nữa kết quả đúng không những cho $3$ số dương, mà còn đúng cho $n$ số dương. Theo dòng suy nghĩ ấy, tôi đi đến bài toán:

**Bài toán 2.** *$n$ số dương $a_1, a_2, \dots, a_n$ có tích $a_1 a_2 \dots a_n \ge 1$. Chứng minh rằng:*

$$a_1^m + a_2^m + \dots + a_n^m \le a_1^{m+1} + a_2^{m+1} + \dots + a_n^{m+1} \tag{5}$$

*với mọi số tự nhiên $m$.*

**Giải.** Ta có theo bất đẳng thức Côsi:

$$a_1 + a_2 + \dots + a_n \ge n\sqrt[n]{a_1 a_2 \dots a_n} \ge n,$$

do đó theo bất đẳng thức Côsi–Bunhiakôpxki:

$$(a_1 + a_2 + \dots + a_n)^2 \le n(a_1^2 + a_2^2 + \dots + a_n^2) \le (a_1^2 + a_2^2 + \dots + a_n^2)(a_1 + a_2 + \dots + a_n),$$

vậy

$$a_1 + a_2 + \dots + a_n \le a_1^2 + a_2^2 + \dots + a_n^2,$$

nói cách khác bất đẳng thức $(5)$ đúng khi $m = 1$.

Giả thiết bất đẳng thức $(5)$ đã đúng cho $m$. Khi đó:

$$\begin{aligned}
(a_1^{m+1} + \dots + a_n^{m+1})^2 &= \left(a_1^{m/2} \cdot a_1^{(m+2)/2} + \dots + a_n^{m/2} \cdot a_n^{(m+2)/2}\right)^2 \\
&\le (a_1^m + \dots + a_n^m)(a_1^{m+2} + \dots + a_n^{m+2}) \\
&\le (a_1^{m+1} + \dots + a_n^{m+1})(a_1^{m+2} + \dots + a_n^{m+2}),
\end{aligned}$$

từ đây suy ra:

$$a_1^{m+1} + \dots + a_n^{m+1} \le a_1^{m+2} + \dots + a_n^{m+2},$$

như vậy bất đẳng thức $(5)$ đúng cho $m + 1$, và theo nguyên lý quy nạp, nó đúng cho mọi số tự nhiên $m$.

Đến đây, thoạt đầu tôi cảm thấy thành công trong việc mở rộng bài toán 1. Nhưng suy nghĩ sâu hơn, tôi giật mình: lẽ nào tác giả bài toán 1 đã biết đặt bài toán, lại không biết mở rộng bài toán của mình? Ý cơ bản của hai bài toán 1 và 2 là một, và quan trọng hơn, phương pháp chứng minh hai bài toán ấy cũng là một. Tóm lại, bài toán 2 chỉ là một mở rộng «tầm thường» của bài toán 1. Chắc chắn rằng tác giả bài toán 1 không muốn làm «ngợp» người đọc, nên chỉ dừng lại ở chỗ nêu lên bài toán 1, để người đọc phải tự suy nghĩ thêm để đi đến bài toán 2; đó là ý đồ của tác giả. Tôi đã mắc vào ý đồ ấy!

Ít lâu sau, suy nghĩ lại về bài toán 2, tôi để ý rằng để đi đến kết luận $(5)$ cho mọi số tự nhiên $m$, không cần giả thiết các số dương $a_1, a_2, \dots, a_n$ có tích $a_1 a_2 \dots a_n \ge 1$, chỉ cần giả thiết nhẹ hơn: các số ấy có tổng $a_1 + a_2 + \dots + a_n \ge n$. Nhưng dùng đến tổng của $n$ số, thì chưa chắc đã cần đến giả thiết $n$ số ấy dương. Và tôi đã đi đến bài toán:

**Bài toán 3.** *$n$ số thực $a_1, a_2, \dots, a_n$ có tổng $a_1 + a_2 + \dots + a_n \ge n$. Có phải chăng*

$$a_1^m + a_2^m + \dots + a_n^m \le a_1^{m+1} + a_2^{m+1} + \dots + a_n^{m+1} \tag{6}$$

*với mọi số tự nhiên $m$?*

Tình hình trở nên gay go, vì ở đây có thể có số âm nên không thể tách các căn bậc hai để sử dụng bất đẳng thức Côsi–Bunhiakôpxki. Vì vậy trước hết phải tìm một cách giải khác của bài toán 2, không dựa vào bất đẳng thức Côsi–Bunhiakôpxki, may ra cách giải ấy có thể áp dụng được vào bài toán 3. Nhìn bất đẳng thức $(6)$ (hay $(5)$) dưới dạng

$$0 \le a_1^m(a_1 - 1) + a_2^m(a_2 - 1) + \dots + a_n^m(a_n - 1),$$

tôi sực nhớ đến bất đẳng thức Trêbưsép.

Vì bất đẳng thức Trêbưsép ít được quen biết so với các bất đẳng thức khác, nên xin nêu ra ở đây, cùng với một cách chứng minh đơn giản mà tôi không thấy trong các sách.

**Bất đẳng thức Trêbưsép.** *Giả sử $a_1 \le a_2 \le \dots \le a_n$ và $b_1 \le b_2 \le \dots \le b_n$. Thế thì*

$$\frac{1}{n}\sum_{k=1}^n a_k \cdot \sum_{k=1}^n b_k \le \sum_{k=1}^n a_k b_k.$$

*Chứng minh.* Đặt

$$a = \frac{1}{n}\sum_{k=1}^n a_k.$$

Khi đó có một chỉ số $i$ sao cho

$$a_1 \le \dots \le a_i \le a \le a_{i+1} \le \dots \le a_n.$$

Ta lấy một số $b$ tùy ý miễn là

$$b_1 \le \dots \le b_i \le b \le b_{i+1} \le \dots \le b_n.$$

Khi đó với mọi $k = 1, 2, \dots, n$, $a_k - a$ và $b_k - b$ có cùng dấu, vậy

$$0 \le (a_k - a)(b_k - b) = a_k b_k - b a_k - a b_k + ab,$$

do đó

$$0 \le \sum_{k=1}^n a_k b_k - b\sum_{k=1}^n a_k - a\sum_{k=1}^n b_k + nab = \sum_{k=1}^n a_k b_k - a\sum_{k=1}^n b_k,$$

thành thử

$$\sum_{k=1}^n a_k b_k \ge a\sum_{k=1}^n b_k = \frac{1}{n}\sum_{k=1}^n a_k \cdot \sum_{k=1}^n b_k.$$

Sau đây là một cách giải khác, đơn giản hơn, của bài toán 2, dựa vào bất đẳng thức Trêbưsép.

Có thể coi rằng $0 \le a_1 \le a_2 \le \dots \le a_n$, do đó

$$0 \le a_1^m \le a_2^m \le \dots \le a_n^m$$

và

$$a_1 - 1 \le a_2 - 1 \le \dots \le a_n - 1.$$

Theo bất đẳng thức Trêbưsép ta có:

$$a_1^m(a_1 - 1) + a_2^m(a_2 - 1) + \dots + a_n^m(a_n - 1) \ge \frac{1}{n}\sum_{k=1}^n a_k^m \cdot \sum_{k=1}^n (a_k - 1) \ge 0 \tag{7}$$

bởi vì $\sum_{k=1}^n (a_k - 1) = \sum_{k=1}^n a_k - n \ge 0$. Như vậy bất đẳng thức $(5)$ được chứng minh.

Cách giải này có thích hợp chăng cho bài toán 3? Với giả thiết của bài toán ấy, ta vẫn có thể coi rằng $a_1 \le a_2 \le \dots \le a_n$ và được

$$a_1 - 1 \le a_2 - 1 \le \dots \le a_n - 1.$$

Nhưng ta chỉ có (do có thể có những $a_k < 0$)

$$a_1^m \le a_2^m \le \dots \le a_n^m$$

khi $m$ lẻ. Hơn nữa để đi đến $(7)$, cần giả thiết thêm

$$\sum_{k=1}^n a_k^m \ge 0.$$

Như vậy với các giả thiết ấy, ta có $(7)$, tức là có $(6)$. Nhưng nếu

$$\sum_{k=1}^n a_k^m < 0,$$

thì do $m + 1$ chẵn, nên $a_k^{m+1} \ge 0$, và $(6)$ là hiển nhiên.

Tóm lại, trả lời cho câu hỏi trong bài toán 3, ta có thể nêu:

**Bài toán 4.** *$n$ số thực $a_1, a_2, \dots, a_n$ có tổng $a_1 + a_2 + \dots + a_n \ge n$. Khi đó với mọi số tự nhiên lẻ $m$:*

$$a_1^m + a_2^m + \dots + a_n^m \le a_1^{m+1} + a_2^{m+1} + \dots + a_n^{m+1}.$$

Có thể nêu lên một dạng «oái oăm» của bài toán 4:

*$n$ số thực $a_1, a_2, \dots, a_n$ có tổng $\ge n$. Chứng minh rằng:*

$$a_1^{1981} + a_2^{1981} + \dots + a_n^{1981} \le a_1^{1982} + a_2^{1982} + \dots + a_n^{1982}.$$

Để ý rằng kết luận của bài toán 4 không còn đúng khi $m$ chẵn. Chẳng hạn với $m = 2$, và bộ $3$ số $(-4, 4, 3)$, từ đó dễ dàng chỉ ra những ví dụ với bộ $n$ số, $n \ge 3$. Đã có thể dừng lại được chưa? Kiểm tra lại lập luận cùng các tình huống đã xét, tôi thấy còn có sơ hở: trường hợp $n = 2$. Suy nghĩ thêm cho trường hợp ấy, tôi đi đến:

**Bài toán 5.** *Hai số thực $a, b$ có tổng $a + b \ge 2$. Thế thì*

$$a^m + b^m \le a^{m+1} + b^{m+1} \tag{8}$$

*với mọi số tự nhiên $m$.*

**Giải.** Có thể coi rằng $a \ge b$. Vì $a + b > 0$, nên $a > -b$, như vậy $a \ge |b|$, do đó với mọi số tự nhiên $m$:

$$a^m \ge |b|^m = |b^m|,$$

tức là $a^m \ge b^m$ và $a^m \ge -b^m$ hay $a^m + b^m \ge 0$.

Ta cũng có $a - 1 \ge b - 1$, nên theo bất đẳng thức Trêbưsép:

$$a^m(a - 1) + b^m(b - 1) \ge \frac{1}{2}(a^m + b^m)[(a - 1) + (b - 1)] \ge 0,$$

từ đó suy ra $(8)$.

Tôi đã kể với các bạn các suy nghĩ xoay xung quanh bài toán 3 cùng với các kết quả mà tôi đã đi đến. Xin thú thật một điều trước khi kết thúc câu chuyện này: để mua vui, tôi đã bắt đầu câu chuyện bằng bài toán 1 mà bây giờ các bạn đã đoán ra tác giả!

Sự thật nào đã đưa tôi đến bài toán 3? Đó là bất đẳng thức quen biết

$$(a + b + c)^2 \le 3(a^2 + b^2 + c^2)$$

đúng cho mọi số thực $a, b, c$. Nhìn vào bất đẳng thức này, một lần tôi có ý nghĩ: nếu $a + b + c \ge 3$ thì sẽ được

$$a + b + c \le a^2 + b^2 + c^2,$$

dạng đặc biệt này gợi ý dạng tổng quát hơn

$$a^m + b^m + c^m \le a^{m+1} + b^{m+1} + c^{m+1},$$

và như thế bài toán 3 được hình thành.

Chúc các bạn yêu toán thành công trong việc sáng tác ra những đề toán mới!
