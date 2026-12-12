---
layout: thtt_article
title: "Sử dụng máy tính bỏ túi như một phương pháp giải toán"
slug: "07-su-dung-may-tinh-bo-tui-nhu-mot-phuong-phap-giai-toan"
section: "Diễn đàn dạy học toán"
author: "Phạm Văn Điệp (GV Hà Trung, Thanh Hóa)"
issue: 345
month: "03"
year: 2006
magazine_pages: "13–14"
pages: "13–14"
lang: vi
permalink: /thtt/345/07-su-dung-may-tinh-bo-tui-nhu-mot-phuong-phap-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Từ khi máy tính bỏ túi xuất hiện và phổ biến rộng rãi đã thật sự gây nên một cuộc cách mạng trong dạy và học toán ở nhà trường phổ thông. Học sinh có thể dùng máy tính thực hiện các phép tính nhanh chóng và chính xác. Trong bài viết này chúng tôi xin giới thiệu một tác dụng của máy tính – một phương pháp giải toán. Các thí dụ dưới đây thực hiện trên các máy tính CASIO *fx-500MS* và *fx-570MS*.

### 1. Máy tính bỏ túi và phương trình

**Thí dụ 1.** *Giải phương trình, bất phương trình:*

1) $\left(\dfrac{2}{3}\right)^{\sin^2 x} + 3^{\cos x} - \log_6 2005 \ge 0$;

2) $x^3 - 3x^2 - 8x + 40 - 8\sqrt[4]{4x + 4} = 0$.

Khi tôi ra hai bài này cho học sinh kết quả thu được không cao lắm. Lớp có 50 học sinh chỉ có hơn 10 em giải được cả hai bài nhưng hầu hết phải dùng đạo hàm và rất phức tạp.

Duy nhất có một em giải câu 1 như sau:

$$\left(\frac{2}{3}\right)^{\sin^2 x} + 3^{\cos x} \le \left(\frac{2}{3}\right)^0 + 3^1 = 4, \qquad \log_6 2005 > \log_6 1296 = 4.$$

Vậy bất phương trình vô nghiệm.

Cách giải ngắn gọn đơn giản nhưng em học sinh này đã phải mất rất nhiều thời gian mới tìm ra được số trung gian để so sánh là 4. Nếu em học sinh kia linh hoạt hơn tính $\log_6 2005$ bằng máy tính để thấy giá trị gần đúng của nó thì thời gian sẽ được rút ngắn đi nhiều: $\log_6 2005 = 4{,}243537\dots$

Câu 2 các em đều cho rằng bài toán này khó mà làm được trong vòng 15 phút. Thực ra dùng máy tính có thể thử tìm được một nghiệm của nó là $x = 3$. Ta biến đổi phương trình trên thành:

$$(x - 3)\left[x^2 - 8 - \frac{32}{\left(\sqrt[4]{4x + 4} + 2\right)\left(\sqrt{4x + 4} + 4\right)}\right] = 0$$

*(Các bạn tự kiểm tra).*

Dễ thấy hàm số $f(x) = x^2 - 8 - \dfrac{32}{\left(\sqrt[4]{4x + 4} + 2\right)\left(\sqrt{4x + 4} + 4\right)}$ đồng biến trên miền xác định của nó, nên $f(x) = 0$ có nghiệm duy nhất (trên $[0, +\infty)$ nếu xét dấu). Vậy kết luận phương trình ban đầu có nghiệm $x = 3$.

Với một em học sinh thành thạo máy tính để giải xong câu 2 chỉ cần 5 phút. Máy tính là công cụ đắc lực để giải các bài toán về phương trình và bất phương trình. Nên dùng máy tính để thử lại nghiệm của phương trình, bất phương trình sau khi giải xong nếu thời gian cho phép.

Với một học sinh lớp 11 thì giải phương trình bậc hai là việc quá quen thuộc. Trên máy tính cũng có chương trình giải nhanh chóng phương trình loại này. Tuy nhiên để học sinh làm quen với khái niệm lập trình nên hướng dẫn các em tìm cách giải phương trình bậc hai trên máy tính mà không dựa vào chương trình cài sẵn. Chẳng hạn làm như sau *(Trên máy fx-570MS)*:

Ta lần lượt đưa vào máy các lệnh bằng phím chữ đỏ để nhập các số $A, B, C$, tính $\sqrt{\Delta}$, tính hai nghiệm (mỗi lần bấm phím đỏ đều cần ấn `ALPHA` trước đó, trừ dấu `(`, `)` và `+`, `-`, `÷`) như sau:

`ABC : D = √(B^2 - 4AC) : (-B + D) ÷ 2A : (-B - D) ÷ 2A`

Kết thúc ta ấn `CALC`. Máy sẽ hiện lần lượt các chữ $A, B, C$. Ta nhập các hệ số của phương trình cần giải tương ứng. Thí dụ PT $x^2 - 5x + 6 = 0$ thì $A$ nhập $1$, $B$ nhập $-5$, $C$ nhập $6$. Ấn `=` sau khi đã nhập xong. Nếu thấy hiện `"Math ERROR"` tức là phương trình vô nghiệm; nếu không máy sẽ lần lượt cho kết quả $A, B, C$, $D$, $x_1$, $x_2$ sau khi ta ấn `=` liên tiếp.

Thí dụ trên cho các em học sinh biết thế nào là thuật toán, nâng cao tầm suy nghĩ của các em. Cách làm trên tương ứng như cách giải trong chương trình cài sẵn của máy. Các thầy, cô giáo có thể cho các em thực hiện bài toán tương tự với hệ bậc nhất hai ẩn, đối xứng, phương trình trùng phương... Hiệu quả sư phạm của loại toán này đặc biệt bổ ích.

### 2. Máy tính bỏ túi và bất đẳng thức

Khi học buổi đầu tiên về bất đẳng thức lượng giác, tôi đã cho các em học sinh làm một thực nghiệm sau đây. Mỗi em dùng máy tính, tự chọn một tam giác có các góc $A, B, C$ tùy chọn rồi tính tổng $T = \cos A + \cos B + \cos C$. Sau khi tổng hợp kết quả từ 50 em học sinh lên bảng, tôi mời một số em nhận xét kết quả. Có vài em phát hiện ra $T \le \dfrac{3}{2}$. Khẳng định rằng $T \le \dfrac{3}{2}$ và yêu cầu các em chứng minh điều đó. Tiết học rất sôi nổi. Các em tiếp thu bài rất tốt.

Máy tính có thể ứng dụng làm công cụ giảng dạy toán trong nhà trường một cách hiệu quả. Khi học đến phần nhận dạng tam giác đều có một điều mà học sinh thường băn khoăn. Ai cũng biết phương pháp chủ yếu để nhận dạng tam giác đều là dùng bất đẳng thức. Các em học sinh thường không biết phải chứng minh bất đẳng thức theo chiều nào.

**Thí dụ 2.** *Nhận dạng $\triangle ABC$ biết:*

$$\sin A + \sin B + \sin C = \frac{3\sqrt{3}}{2}.$$

Tôi khuyên các em học sinh dùng máy tính làm hai bước sau:

- *Bước 1.* Thay thử $A = 60^\circ; B = 60^\circ; C = 60^\circ$ xem có xảy ra đúng đẳng thức không. Nếu đúng đây là loại nhận dạng có kết quả là tam giác đều.
- *Bước 2.* Chọn một tam giác có $A, B, C$ tùy ý rồi thử sẽ thấy được một bất đẳng thức. Chẳng hạn với $A = 22^\circ; B = 55^\circ; C = 103^\circ$ thì $\sin A + \sin B + \sin C \approx 2{,}168128703 < \dfrac{3\sqrt{3}}{2}$. Khi đã có định hướng học sinh chỉ cần chứng minh $\sin A + \sin B + \sin C \le \dfrac{3\sqrt{3}}{2}$.

Cách làm trên cho học sinh thấy để giải một bài toán không chỉ có suy luận lôgic mà còn phải có linh cảm toán học, dự đoán được quy luật, các bước đi đến kết quả.

Máy tính bỏ túi còn có thể giúp giải nhanh các hệ phương trình, giải các bài tập về thống kê. Phức tạp hơn một chút là các bài tập về dãy, chẳng hạn như bài tập về dãy Fibonaci máy tính bỏ túi có thể giải nhanh chóng. Do khuôn khổ của báo nên xin được dừng bài viết ở đây. Mong các bạn đồng nghiệp có thêm bài viết về sử dụng máy tính bỏ túi để giải toán, giúp học sinh phát triển tư duy thuật toán.
