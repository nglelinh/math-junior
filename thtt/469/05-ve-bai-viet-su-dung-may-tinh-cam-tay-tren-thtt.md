---
layout: thtt_article
title: "Về bài viết: Sử dụng máy tính cầm tay ... trên TH&TT"
slug: 05-ve-bai-viet-su-dung-may-tinh-cam-tay-tren-thtt
section: "Bạn đọc trao đổi"
author: "Thọ Chế Quốc Ân (TP. Hồ Chí Minh)"
issue: 469
month: "07"
year: 2016
magazine_pages: "9–11"
pages: [11, 12, 13]
lang: vi
permalink: /thtt/469/05-ve-bai-viet-su-dung-may-tinh-cam-tay-tren-thtt/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/photos/header-ban-doc-trao-doi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc trao đổi">
</figure>

TH&TT tháng 4 và tháng 5/2016 có đăng các bài về sử dụng máy tính cầm tay để giải phương trình, và mục BẠN ĐỌC TRAO ĐỔI cũng đã đề cập đến vấn đề khôi phục lại chính xác nghiệm vô tỉ. Tuy nhiên, theo nhận xét của tôi, chúng ta vẫn chưa thể giải quyết được vấn đề trong trường hợp tổng quát khi nghiệm cần tìm có dạng

$$x = \frac{a + b\sqrt{c}}{d} \quad (\text{với } a, b, c, d \in \mathbb{Z} \text{ và } c, d > 1).$$

### Thí dụ 1
*(Đề kiểm tra chất lượng của TTBDVH Lý Tự Trọng, Q.1, TP. Hồ Chí Minh).* Giải phương trình:

$$(2x + 13)\sqrt{x - 1} + 9\sqrt{10 - x} = 3x\sqrt{x + 2} \quad (1).$$

Bấm máy tính, lệnh `SHIFT SOLVE`, chỉ cho ta đúng duy nhất 1 nghiệm bằng $9{,}779949748$.

Nếu chỉ mò tìm theo bảng tra hay `MOD 7` thì khó mà tìm được nghiệm chính xác là $\dfrac{29 + 6\sqrt{11}}{5}$.

Đây là 1 thí dụ hay, minh họa cho lớp phương trình vô tỉ chỉ có đúng 1 nghiệm vô tỉ (nghiệm vô tỉ liên hợp kia không thỏa mãn). Lời giải gốc bằng phép đặt 3 ẩn phụ và phải qua quá trình tính toán hệ số bất định rất dài chúng ta mới có được nhân tử:

$$(-5x^2 + 58x - 89)\left[\frac{9}{(2\sqrt{(x - 1)(10 - x)} + x - 7)(\sqrt{x - 1} + \sqrt{10 - x} + \sqrt{x + 2})} + \frac{\sqrt{x + 2}}{2\sqrt{(x + 2)(x - 1)} + 3x - 9}\right] = 0.$$

Trong bài viết trao đổi này, chúng ta sẽ nói về cách tổng quát để khôi phục lại nghiệm vô tỉ có chứa căn bậc 2 rồi giải lại ví dụ trên dưới sự trợ giúp của máy tính (dùng phương pháp nhân lượng liên hợp). Trước tiên, xin nhắc lại 2 kết quả đã có trong bộ môn PHƯƠNG PHÁP TÍNH dưới ngôn ngữ Toán trung học phổ thông như sau:

**Kết quả 1.** Một số vô tỉ có chứa căn bậc 2 có dạng $x = \dfrac{a + b\sqrt{c}}{d}$ ở trên luôn biểu diễn được dưới dạng một liên phân số tuần hoàn.

**Kết quả 2.** Cho đa thức $P_n(x)$ (bậc $n \ge 2$) với hệ số hữu tỉ. Nếu $P_n(x)$ có nghiệm vô tỉ $x_1 = \dfrac{a + b\sqrt{c}}{d}$ thì $P_n(x)$ cũng sẽ có nghiệm vô tỉ $x_2 = \dfrac{a - b\sqrt{c}}{d}$. (Ta gọi $x_2$ là nghiệm liên hợp với $x_1$).

Vận dụng 2 kết quả trên, trước tiên, chúng ta sẽ đi khôi phục lại chính xác lại nghiệm $X = 9{,}779949748$ rồi sau đó hình thành cách giải thông qua máy tính cầm tay theo các bước như sau:

**Bước 1.** Biểu diễn nghiệm $X = 9{,}779949748$ dưới dạng liên phân số, ta có:

$X = 9{,}779949748 = 9 + 0{,}779949748$ (cần lưu ý là sẽ có phần thập phân nào đó sẽ được lặp lại) nên:

$$X - 9 = 0{,}779949748 = \frac{1}{1{,}282133884} = \frac{1}{1 + 0{,}282133884}$$

$$= \frac{1}{1 + \dfrac{1}{3{,}544416527}} = \frac{1}{1 + \dfrac{1}{3 + \dfrac{1}{1{,}836828881}}} = \frac{1}{1 + \dfrac{1}{3 + \dfrac{1}{1 + \dfrac{1}{1{,}194987437}}}}$$

$$= \frac{1}{1 + \dfrac{1}{3 + \dfrac{1}{1 + \dfrac{1}{1 + \dfrac{1}{5{,}128535535}}}}} = \frac{1}{1 + \dfrac{1}{3 + \dfrac{1}{1 + \dfrac{1}{1 + \dfrac{1}{5 + \dfrac{1}{7 + 0{,}779949754}}}}}}$$

$$= \frac{1}{1 + \dfrac{1}{3 + \dfrac{1}{1 + \dfrac{1}{1 + \dfrac{1}{5 + \dfrac{1}{7 + X - 9}}}}}} = \frac{1}{1 + \dfrac{1}{3 + \dfrac{1}{1 + \dfrac{1}{1 + \dfrac{1}{5 + \dfrac{1}{X - 2}}}}}}.$$

Thu gọn ngược lại từ dưới lên ta sẽ có phương trình:

$$X - 9 = \frac{39X - 71}{50X - 91} \Leftrightarrow 5X^2 - 58X + 89 = 0 \Leftrightarrow \left[\begin{array}{l} X = \dfrac{29 + 6\sqrt{11}}{5} \\[6pt] X = \dfrac{29 - 6\sqrt{11}}{5}. \end{array}\right.$$

Đối chiếu lại ta sẽ có nghiệm $X = 9{,}779949748$ chính là $\dfrac{29 + 6\sqrt{11}}{5}$.

**Bước 2.** Tìm biểu thức liên hợp. Nhờ cách khôi phục ở trên, ta cũng đồng thời tìm được nghiệm liên hợp, từ đó sử dụng phương pháp liên hợp (đã nêu trong báo TH&TT tháng 5/2016 của tác giả VŨ SỸ MINH). Từ kết quả 2, lưu ý rằng, nghiệm liên hợp không phải là nghiệm của PT $(1)$, (mà là nghiệm của phương trình hệ quả phía sau) nhưng chúng ta vẫn dùng được nghiệm liên hợp này để tìm ra biểu thức liên hợp $ax + b$, (hoặc vẫn còn một cách khác, chỉ cần dùng đúng 1 nghiệm chính xác ở trên chúng ta vẫn có thể tìm ra được biểu thức liên hợp, sẽ được đề cập trong bài viết khác), ta có lời giải như sau:

Xét phương trình:

$$(2x + 13)\sqrt{x - 1} + 9\sqrt{10 - x} = 3x\sqrt{x + 2} \quad (1)$$

với $1 \le x \le 10$. Ta có:

$$(1) \Leftrightarrow (2x + 13)\sqrt{x - 1} = 3x\sqrt{x + 2} - 9\sqrt{10 - x}$$

$$\Rightarrow (4x^2 + 52x + 169)(x - 1) = 9x^2(x + 2) + 81(10 - x) - 54x\sqrt{-x^2 + 8x + 20} \quad (\text{PT hệ quả})$$

$$\Leftrightarrow 5x^3 - 3x^2 - 549x + 979 - 27x\left(2\sqrt{-x^2 + 8x + 20} - (13 - x)\right) = 0$$

$$\Leftrightarrow (5x^2 - 58x + 89)(x + 11) + \frac{27x(5x^2 - 58x + 89)}{2\sqrt{-x^2 + 8x + 20} + 13 - x} = 0$$

$$\Leftrightarrow (5x^2 - 58x + 89)\left[x + 11 + \frac{27x}{2\sqrt{-x^2 + 8x + 20} + 13 - x}\right] = 0$$

$$\Leftrightarrow 5x^2 - 58x + 89 = 0 \quad (\text{vì biểu thức trong móc vuông } [\,] > 0 \text{ với } 1 \le x \le 10)$$

$$\Leftrightarrow \left[\begin{array}{l} x = \dfrac{29 + 6\sqrt{11}}{5} \\[6pt] x = \dfrac{29 - 6\sqrt{11}}{5}. \end{array}\right.$$

Thử lại vào PT $(1)$, ta chỉ nhận đúng 1 nghiệm $x = \dfrac{29 + 6\sqrt{11}}{5}$.

*Nhận xét.* Nhờ đưa về phương trình hệ quả, chúng ta có thể tìm được 2 nghiệm liên hợp (có tổng và tích là số hữu tỉ), nên ở ví dụ trên chúng ta vẫn có thể né cách khôi phục nghiệm theo phương pháp liên phân số. Tuy nhiên, gặp những bài khác, vẫn chỉ có đúng 1 nghiệm vô tỉ mà không thể đưa về phương trình hệ quả để giải, mà đòi hỏi phải phát hiện được một đánh giá "tinh tế" (như phải chỉ ra được hàm đặc trưng không dễ nhìn,...) thì cách khôi phục nghiệm này có vẻ rất hữu hiệu trong tình huống này. Chúng ta chỉ việc đánh giá phương trình đã cho có tối đa 1 nghiệm (bằng cách đánh giá đạo hàm không đổi dấu) và sau đó chỉ ra nghiệm đã khôi phục là thỏa mãn duy nhất. Cụ thể như bài toán sau đây:

---

### Thí dụ 2
Giải phương trình:

$$\left(\frac{1}{\sqrt{x - 1}} - \frac{\sqrt{x - 1}}{x^2}\right) \text{... } \Rightarrow \frac{1}{x^2(x - 1)} = \frac{4(1 + \sqrt{4x - 3})}{x + \sqrt{x^2 + x}} \quad (2).$$

Vế trái của PT $(2)$ sau khi thu gọn sẽ mất hết $\sqrt{x - 1}$. Tuy nhiên mục đích của đề bài chính là cho ta điều kiện $x > 1$.

Trước tiên, chúng ta hãy xem lời giải "chính thống" của bài toán này:

Với $x > 1$, ta có:

$$(2) \Leftrightarrow \frac{1}{x^2(x - 1)} = \frac{4(1 + \sqrt{4x - 3})}{x + \sqrt{x^2 + x}}$$

$$\Leftrightarrow \frac{x + \sqrt{x^2 + x}}{x^2} = 4(x - 1)(1 + \sqrt{4x - 3})$$

$$\Leftrightarrow \frac{1}{x} + \frac{1}{x}\sqrt{1 + \frac{1}{x}} = (4x - 4) + (4x - 4)\sqrt{1 + (4x - 4)}$$

$$\Leftrightarrow f\left(\frac{1}{x}\right) = f(4x - 4) \quad (\text{với } f(t) = t + t\sqrt{1 + t}, \, t > 0)$$

$$\Leftrightarrow \frac{1}{x} = 4x - 4 \quad \left(\text{do } f \text{ đồng biến, vì } f'(t) = 1 + \sqrt{1 + t} + \frac{t}{2\sqrt{1 + t}} > 0, \, \forall t > 0\right)$$

$$\Leftrightarrow 4x^2 - 4x - 1 = 0 \Leftrightarrow \left[\begin{array}{l} x = \dfrac{1 + \sqrt{2}}{2} \\[6pt] x = \dfrac{1 - \sqrt{2}}{2}. \end{array}\right.$$

Do $x > 1$ nên PT $(2)$ có nghiệm duy nhất $x = \dfrac{1 + \sqrt{2}}{2}$.

Lời giải này quả thật ngắn gọn, nhưng để nhìn ra hàm $f(t)$ như trên thì thật không đơn giản và nhanh chóng được.

Chúng ta hãy thử xem xét bài toán này dưới sự trợ giúp của máy tính như thế nào!

Trước tiên, bấm máy tính tìm nghiệm, ta được đúng duy nhất 1 nghiệm là $X = 1{,}207106781$.

Dùng phương pháp liên phân số ở trên ta khôi phục lại được nghiệm chính xác là $X = \dfrac{1 + \sqrt{2}}{2}$.

Vậy liệu có thể dùng cách nào đó để đánh giá PT $(2)$ có đúng duy nhất 1 nghiệm được chăng?

Quả thật là được. Chuyển hết $x$ sang 1 bên, ta sẽ chứng minh vế trái là hàm đơn điệu tăng.

Với $x > 1$, ta có:

$$(2) \Leftrightarrow \frac{1}{x^2(x - 1)} = \frac{4(1 + \sqrt{4x - 3})}{x + \sqrt{x^2 + x}} \Leftrightarrow 4x(x - 1)(1 + \sqrt{4x - 3})(\sqrt{x^2 + x} - x) = 1 \quad (3).$$

Nhận thấy các hàm:
- $h(x) = 4x(x - 1)(1 + \sqrt{4x - 3})$ là hàm đồng biến với $\forall x > 1$ (vì $h'(x) > 0, \forall x > 1$) và $h(x) > 0, \forall x > 1$.
- $g(x) = \sqrt{x^2 + x} - x$ là hàm đồng biến với $\forall x > 1$ (vì $g'(x) = \dfrac{2x + 1}{2\sqrt{x^2 + x}} - 1 = \dfrac{1}{2\sqrt{x^2 + x}(2x + 1 + 2\sqrt{x^2 + x})} > 0, \forall x > 1$), đồng thời $g(x) > 0, \forall x > 1$.

Do đó, nếu đặt $\text{VT}(3) = f(x) = h(x)g(x)$ thì $f'(x) = h'(x)g(x) + h(x)g'(x) > 0, \forall x \in (1; +\infty)$.

Suy ra PT $(3)$ có tối đa 1 nghiệm. Mà $f\left(\dfrac{1 + \sqrt{2}}{2}\right) = 0$ nên PT $(3)$ có đúng 1 nghiệm là $\dfrac{1 + \sqrt{2}}{2}$. Từ đó, PT $(2)$ cũng có duy nhất 1 nghiệm là $\dfrac{1 + \sqrt{2}}{2}$.

---

Một ứng dụng quan trọng khác cho phương pháp khôi phục nghiệm trong việc giải phương trình vô tỉ, đó chính là tự truy ra nghiệm còn lại (nghiệm liên hợp) khi **"máy tính không thể quét hết nghiệm"** bằng lệnh `SHIFT SOLVE`.

Nghe có vẻ khó tin, nhưng bạn đọc hãy thử lấy máy tính (CASIO 570 ES PLUS, CASIO 570 VN PLUS, VINACAL 570 ES PLUS II,...) ra bấm thử phương trình này xem thế nào!

$$\sqrt[3]{14 - x^3} - 2\sqrt{x^2 - 2x - 1} = 2 - x \quad (4).$$

Hiển nhiên, mỗi lần bấm lệnh `SHIFT SOLVE`, máy tính đều yêu cầu ta nhập một giá trị $X$ vào để từ đó máy tính quét tìm nghiệm, và sẽ trả ra màn hình 1 nghiệm gần nhất với giá trị ta nhập ban đầu. Với PT $(4)$ ở trên, lời giải gốc bằng phép đặt ẩn phụ sẽ có 2 nghiệm là $x = 1 \pm \sqrt{2}$.

Nếu giải bằng phương pháp liên hợp, ta phải bắt đầu bằng việc bấm máy tính tìm nghiệm rồi từ đó mới tìm được biểu thức liên hợp. Tuy nhiên, bản thân tôi sử dụng tất cả 10 máy tính khác nhau để bấm (gồm 3 máy CASIO 570VN PLUS, 4 máy CASIO 570ES PLUS, 3 máy VINACAL 570ES PLUS II), thì hầu như các máy chỉ tìm ra được 1 nghiệm là $-0{,}414213562$ khi nhập lệnh `SHIFT SOLVE` tại $X = -3$, còn nhập lệnh `SHIFT SOLVE` tại $X = 3$ thì 9 máy đều báo `CAN'T SOLVE`, duy chỉ có 1 máy CASIO 570VN PLUS mới nhất (được mở hộp dùng lần đầu tiên) mới hiển thị ra nghiệm kia. Tuy nhiên bấm lại máy này lần thứ 2 cũng lại báo `CAN'T SOLVE` !!!

Tuy vậy, nhờ khôi phục lại được nghiệm đầu, ta sẽ có được nghiệm liên hợp còn lại, từ đó thử lại vào PT $(4)$ thấy rằng nghiệm liên hợp này cũng là nghiệm của PT $(4)$, và cũng giải quyết bài toán trên theo phương pháp liên hợp một cách nhẹ nhàng.

Còn vấn đề máy tính không thể quét hết nghiệm PT $(4)$ ở trên vẫn đang là một câu hỏi chưa được giải đáp trọn vẹn. Kính mong bạn đọc cùng chung tay giải quyết!
