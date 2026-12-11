---
layout: thtt_article
title: "Bài toán Ramxay"
slug: "02-bai-toan-ramxay"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Lê Thống Nhất"
issue: 126
month: "7–8"
year: 1982
magazine_pages: "4–6"
lang: vi
permalink: /thtt/126/02-bai-toan-ramxay/
---

Đó chính là nội dung của bài toán 1/117 câu a, trên báo *Toán học và tuổi trẻ*, mà bạn Vũ Đình Hòa đã sưu tầm, giới thiệu với các bạn. Ta nhắc lại bài toán: *«Từ 6 người tùy ý ta có thể chọn ra 3 người, đôi một quen biết nhau, hoặc đôi một không quen biết nhau».* Bài toán được giải nhờ phép suy luận khá hay. Hãy lấy ra 1 người tùy ý mà ta gọi là $A$, còn lại 5 người ta chia thành 2 nhóm theo quan hệ quen hoặc không quen $A$, như vậy sẽ có một nhóm có nhiều hơn 2 người, ta gọi nhóm này là $\mathcal{H}$ và ta lấy 3 người của $\mathcal{H}$. Nếu nhóm $\mathcal{H}$ quen $A$ thì ta thấy có 2 khả năng:

1. 3 người trong $\mathcal{H}$ không hề quen nhau thì bài toán giải xong.
2. 3 người trong $\mathcal{H}$ có 2 người quen nhau thì 2 người này cùng $A$ lập thành nhóm 3 người đôi một quen nhau, bài toán giải xong.

Nếu nhóm $\mathcal{H}$ không quen $A$, ta cũng có 2 khả năng:

1. 3 người trong $\mathcal{H}$ quen nhau đôi một thì bài toán giải xong.
2. 3 người trong $\mathcal{H}$ có 2 người không quen nhau thì 2 người này cùng $A$ lập thành nhóm 3 người không hề quen nhau, bài toán giải xong.

Vậy thực chất của bài toán này là cho $6$ *đối tượng* và $2$ *quan hệ* để nối 2 đối tượng với nhau. Các đối tượng ở đây là «người» và 2 quan hệ là «quen» và «không quen». Phát biểu trừu tượng bài toán dưới dạng sau: *«Cho 6 đối tượng và giữa 2 đối tượng được ràng buộc bởi 1 trong 2 quan hệ I hoặc II. Thế thì tìm được 3 đối tượng mà đôi một ràng buộc nhau bởi cùng một quan hệ».*

Cách phát biểu trừu tượng cho ta thấy thực chất của vấn đề để từ đó có thể phát biểu bài toán thành nhiều dạng bằng cách hãy cụ thể các đối tượng và các quan hệ. Chẳng hạn:

1. Cho các đối tượng là «điểm trên mặt phẳng» và 2 quan hệ là «nối với nhau bởi 1 đường cong» và «không nối với nhau bởi 1 đường cong» ta có bài toán: *«Cho 6 điểm trên mặt phẳng và trên mặt phẳng có rất nhiều đường cong. Chứng minh luôn tìm được 3 điểm mà hoặc là chúng được nối đôi một bởi các đường cong hoặc là chúng không được nối với nhau đôi một bởi các đường cong».*
2. Cho các đối tượng là «điểm trên mặt phẳng mà không có 3 điểm nào thẳng hàng» và 2 quan hệ là «nối với nhau bởi đoạn thẳng màu đỏ» và «nối với nhau bởi đoạn thẳng màu xanh» ta có bài toán: *«Cho 6 điểm không có 3 điểm nào thẳng hàng trên mặt phẳng. Giữa 2 điểm bất kỳ được nối với nhau bởi 1 đoạn thẳng đỏ hoặc xanh. Chứng minh tồn tại một tam giác mà đỉnh là trong các điểm đã cho, có các cạnh được tô bởi cùng 1 màu».*

Các bạn hãy phát biểu thêm cho nhiều dạng khác. Bây giờ ta khai thác tới bài toán. Trước hết ta chú ý tới những số lượng:

1. Có $6$ đối tượng.
2. Có $2$ quan hệ.
3. Tìm được $3$ đối tượng có cùng quan hệ.

Giữa các con số $6, 2, 3$ có liên quan gì trong bài toán? Có thể thay 1 trong 3 con số đó mà bài toán vẫn đúng hay không? Ta thử thay con số $6$ bởi một số $n > 6$ thì bài toán hiển nhiên đúng, còn nếu thay số $6$ bởi số $n < 6$ thì bài toán không đúng. Ta cho phản ví dụ khi $n = 5$, bởi sơ đồ 1. Với $n = 4; 3$ chỉ việc bớt $1; 2$ đối tượng ở sơ đồ 1 là ta có phản ví dụ. Như vậy con số $6$ là con số nhỏ nhất để bài toán thỏa mãn. Thế là ta có bài toán:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/126/figures/fig-02-sodo1.svg' | relative_url }}" alt="Sơ đồ 1: Phản ví dụ với n = 5 đối tượng và 2 quan hệ">
  <figcaption>Sơ đồ 1</figcaption>
</figure>

*«Trong một hội nghị người ta cần tìm ra 3 người hoặc là đều cùng quen nhau đôi một hoặc là không hề quen nhau, vậy chỉ cần lấy ít nhất bao nhiêu người một cách hú họa để trong số những người này sẽ chọn được 3 người theo yêu cầu?»*

Các bạn hãy phát biểu dạng trừu tượng và các dạng cụ thể khác của bài toán vừa nêu.

Bây giờ ta tìm cách thay con số $2$ của bài toán. Nếu thay số $2$ bởi số $1$ thì bài toán là tầm thường. Nếu thay số $2$ bởi số $m > 2$ thì thế nào? Ta xét trường hợp $m = 3$, khi đó bài toán trở thành: *«Cho 6 đối tượng và giữa 2 đối tượng bất kỳ ràng buộc bởi 1 trong 3 quan hệ I, II, III, thế thì tồn tại 3 đối tượng mà đôi một ràng buộc nhau bởi cùng một quan hệ».*

Ta thấy bài toán này sai, bằng cách cho phản ví dụ bằng sơ đồ 2. Ta thấy sơ đồ 2 là phát triển từ sơ đồ 1 bằng cách thêm đối tượng $6$ và cho đối tượng này quan hệ với 5 đối tượng kia bằng quan hệ III.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/126/figures/fig-02-sodo2.svg' | relative_url }}" alt="Sơ đồ 2: Phản ví dụ với n = 6 đối tượng và 3 quan hệ">
  <figcaption>Sơ đồ 2</figcaption>
</figure>

Như vậy là phải thay số $6$ hoặc số $3$ trong bài toán khi $m = 3$ để bài toán đúng. Nếu thay số $3$ bởi số $t > 3$ thì bài toán càng sai khi giữ nguyên số $6$, còn $t = 2$ thì bài toán tầm thường. Vậy ta giữ $t = 3$ còn thay số $6$ bởi số $n$ nào cho thích hợp?

Khi nghiên cứu lời giải của trường hợp $n = 6$, $m = 2$, $t = 3$, ta thấy khi lấy bớt đi một đối tượng thì số còn lại chia thành 2 nhóm không bằng nhau về số lượng. Tương tự như vậy khi $m = 3$ thì sau khi lấy 1 đối tượng $A$ thì số còn lại phải chia thành 3 nhóm theo quan hệ đối với $A$ và số lượng 3 nhóm này cũng không bằng nhau, hơn nữa phải có một nhóm $\mathcal{H}$ đặc biệt với số lượng thích hợp để lập luận cho bài toán đúng. Giả sử nhóm $\mathcal{H}$ quan hệ với $A$ theo quan hệ I, mà trong các đối tượng thuộc $\mathcal{H}$ có 2 đối tượng quan hệ I với nhau thì bài toán đúng (nhưng điều này vẫn là may mắn), ta phải xét đến trong $\mathcal{H}$ không hề có quan hệ I, vậy các đối tượng của $\mathcal{H}$ chỉ quan hệ với nhau bởi 2 quan hệ II và III, để bài toán đúng với $\mathcal{H}$ thì $\mathcal{H}$ phải có $6$ đối tượng là ít nhất (theo trường hợp đã xét). Vậy toàn bộ phải có ít nhất là $17$ đối tượng (vì $17 - 1 = 16$ mà $16$ chia $3$ phải có nhóm $\mathcal{H}$ đặc biệt ít nhất $6$ đối tượng), thì ta lập luận hoàn toàn giống như bài toán ban đầu và có kết quả đúng. Ta có bài toán:

*«Cho 17 đối tượng và giữa 2 đối tượng bất kỳ ràng buộc nhau bởi 1 trong 3 quan hệ I, II, III. Thế thì tồn tại 3 đối tượng đôi một ràng buộc nhau bởi cùng 1 quan hệ».*

Thật lý thú khi cho $17$ đối tượng là $17$ nhà bác học, còn quan hệ ràng buộc là «trao đổi 1 trong 3 đề tài», ta có bài toán số 4 của kỳ thi vô địch toán quốc tế lần thứ 6 tổ chức tại Liên Xô năm 1964.

Vậy con số $17$ có thể là con số nhỏ nhất trong khi $m = 3$ và $t = 3$ hay không? Các bạn hãy cho phản ví dụ khi $n = 16$ để khẳng định câu hỏi trên.

Nếu giữ nguyên $t = 3$ thì khi thay đổi $m$ ta phải thay đổi $n$. Gọi $U_m$ là số đối tượng ít nhất ứng với $m$ quan hệ để bài toán với $t = 3$ đúng, ta dự đoán một công thức truy hồi sau:

$$U_m = m(U_{m-1} - 1) + 2.$$

Chẳng hạn: $U_1 = 3$; $U_2 = 2(3 - 1) + 2 = 6$; $U_3 = 3(6 - 1) + 2 = 17$.

Theo công thức dự đoán thì:

$$U_4 = 4(17 - 1) + 2 = 66, \quad \text{v.v...}$$

Ta chứng minh bằng quy nạp công thức này dễ dàng, đề nghị các bạn hãy thực hiện.

Bây giờ ta lại đi theo một hướng khác của bài toán mà như phần b bài 1/117 đã gợi ý tức là ở phần b bài 1/117 bạn Vũ Đình Hòa cho $n = 18$; $m = 2$, $t = 4$. Tức là giữ nguyên con số $m = 2$ của bài toán còn thay đổi $n$ và $t$. Thực chất ở đây con số $t = 4$ cần ấn định trước, còn phải truy con số $n$. Với $n = 18$ bài toán đúng nhưng đây đã phải là con số nhỏ nhất chưa? Nếu gọi $V_t$ là số đối tượng nhỏ nhất cần có ứng với $t$ để bài toán đúng khi cho $m = 2$ quan hệ thì có thể tính được $V_t$ qua $t$ và $V_{t-1}$ theo công thức truy hồi nào?

Sau cùng các bạn thử thay đổi cả $m$ và $t$ để tìm $Q_{m, t}$ đối tượng nhỏ nhất để bài toán đúng?

Mong các bạn tiếp tục suy nghĩ và chúng ta sẽ trở lại gặp nhau trên tờ báo này.
