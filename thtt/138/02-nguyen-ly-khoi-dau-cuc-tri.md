---
layout: thtt_article
title: "Nguyên lý «Khởi đầu cực trị»"
slug: "02-nguyen-ly-khoi-dau-cuc-tri"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Đỗ Bá Khang"
issue: 138
month: "7–8"
year: 1984
magazine_pages: "2–4"
lang: vi
permalink: /thtt/138/02-nguyen-ly-khoi-dau-cuc-tri/
---

Trong khi giải toán ở nhà trường cũng như ở các kỳ thi học sinh giỏi, chúng ta thường phải vận dụng 3 nguyên lý chứng minh: đó là nguyên lý phản chứng, nguyên lý quy nạp và nguyên lý Đirichlê (về nguyên lý Đirichlê có thể xem thêm bài «Nguyên tắc Đi-rich-lê, những chiếc lồng và các chú thỏ» đăng trong báo *Toán học và Tuổi trẻ* số 71). Bài báo này muốn giới thiệu với các bạn 1 nguyên lý chứng minh thứ tư có thể sử dụng khá tốt cho rất nhiều bài toán thuộc các dạng hoàn toàn khác nhau, đó là nguyên lý «Khởi đầu cực trị».

Nội dung của nguyên lý phát biểu như sau:

*Trong một tập hợp hữu hạn (khác rỗng) các số thực luôn có thể chọn được số bé nhất và số lớn nhất.*

Vì cách chứng minh rất đơn giản nên nhường cho bạn đọc tự thực hiện lấy. Tác giả chỉ xin phép minh họa việc áp dụng nguyên lý này bằng các ví dụ cụ thể:

**Ví dụ 1.** $n$ bạn học sinh thi đấu bóng bàn theo nguyên tắc đấu vòng tròn. Chứng minh rằng luôn có thể xếp cả $n$ bạn theo hàng dọc sao cho người đứng trước thắng người đứng kề sau.

**Giải.** Xét tất cả các cách xếp 1 số bạn thành hàng dọc sao cho người đứng trước thắng người đứng kề sau. Vì cách xếp như vậy bao giờ cũng tồn tại và số cách xếp chỉ là hữu hạn nên theo nguyên lý khởi đầu cực trị ta có thể chọn cách xếp có nhiều bạn nhất. Ta sẽ chứng minh rằng cách xếp đó phải có cả $n$ bạn học sinh.

Thật vậy, giả sử cách xếp đó chỉ gồm có $k < n$ bạn, theo thứ tự là $A_1, A_2, \dots, A_k$. Khi đó xét bạn $B$ không xếp trong hàng. Theo nguyên tắc đấu vòng tròn, $B$ phải đấu với cả $A_1, A_2, \dots, A_k$. Ta thấy $B$ không thể thắng $A_1$ vì nếu thắng thì ta đã có được 1 cách xếp nhiều hơn $k$ người là $B, A_1, A_2, \dots, A_k$ trái với cách chọn $A_1, A_2, \dots, A_k$. Do đó $B$ thua $A_1$. Nhưng khi đó $B$ không thể thắng $A_2$ vì nếu thắng ta lại có cách xếp $A_1, B, A_2, A_3, \dots, A_k$. Do đó $B$ thua $A_2$. Lập luận tương tự ta suy ra $B$ thua $A_k$. Nhưng khi đó ta lại cũng có cách xếp đông hơn: $A_1, A_2, \dots, A_k, B$. Trong mọi trường hợp ta đều thấy vô lý. Vậy $k$ phải bằng $n$ (đpcm).

**Ví dụ 2.** Trên mặt phẳng cho $2n$ điểm không có 3 điểm nào thẳng hàng, trong đó có $n$ điểm màu đỏ và $n$ điểm màu xanh. Chứng minh rằng tồn tại cách nối tất cả các điểm đỏ với các điểm xanh bởi $n$ đoạn thẳng không có điểm chung.

**Giải.** Xét tất cả các cách nối $n$ cặp điểm đỏ – xanh bởi $n$ đoạn thẳng. Vì cách nối là tồn tại và số các cách nối là hữu hạn ta chọn cách nối có tổng độ dài các đoạn thẳng là ngắn nhất. Ta sẽ chứng minh đó là cách nối phải tìm. Thật vậy, nếu có 2 đoạn $AX$ và $BY$ cắt nhau tại điểm $O$ ($A, B$ màu đỏ còn $X, Y$ màu xanh). Khi đó nếu ta thay 2 đoạn $AX$ và $BY$ bởi 2 đoạn $AY$ và $BX$ và giữ nguyên các đoạn kia thì do

$$AY + BX < (AO + OY) + (BO + OX) = AX + BY$$

ta được 1 cách nối mới có tổng độ dài các đoạn bé hơn. Điều này trái với cách chọn ban đầu của chúng ta, vậy suy ra đpcm.

**Ví dụ 3 (Bài toán Xín-véc-te).** Trên mặt phẳng cho $n$ điểm ($n \ge 3$). Biết rằng mỗi đường thẳng đi qua 2 điểm bất kỳ đều đi qua một điểm thứ ba. Chứng minh rằng cả $n$ điểm thẳng hàng.

**Giải.** Giả sử $n$ điểm không thẳng hàng. Ứng với mỗi điểm ta xét các khoảng cách dương từ điểm đó tới tất cả các đường thẳng đi qua 2 trong số các điểm còn lại. Vì số khoảng cách đó là hữu hạn mà số điểm cũng hữu hạn nên ta có thể chọn khoảng cách bé nhất trong tất cả các khoảng cách được xét. Gọi đó là khoảng cách từ điểm $A$ đến đường thẳng $BC$. Hạ $AH \perp BC$. Theo điều kiện đầu bài, đường thẳng $BC$ còn đi qua điểm thứ ba $D$. Ta thấy hai trong số ba điểm $B, C, D$ phải nằm về một phía của điểm $H$. Giả sử $C$ và $D$ nằm về 1 phía của $H$. Xét tam giác $ACD$ có $\widehat{C}$ tù nên khoảng cách từ $C$ đến $AD$ bé hơn khoảng cách từ $A$ đến $CD$ trái với cách chọn $A, B, C$. Tương tự nếu $B$ và $D$ hay $B$ và $C$ ở về cùng một phía của $H$, ta cũng suy ra khoảng cách từ $A$ đến $BC$ không phải bé nhất. Mâu thuẫn chứng tỏ tất cả các điểm đều cùng nằm trên một đường thẳng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/138/figures/fig-02-h1.svg' | relative_url }}" alt="Minh họa Bài toán Sylvester: đường cao AH xuống đường thẳng chứa B, H, C, D">
  <figcaption>Minh họa Ví dụ 3 (Bài toán Sylvester)</figcaption>
</figure>

**Ví dụ 4.** Chứng minh rằng với mọi số $n$ nguyên $> 1$, $2^n - 1$ không chia hết cho $n$.

**Giải.** Giả sử có số $n > 1$ sao cho $2^n - 1 \mathrel{\vdots} n$. Khi đó $n$ lẻ. Gọi $p$ là ước số nguyên tố bé nhất của $n$. Do $p$ cũng lẻ nên $(2, p) = 1$ và theo định lý Phéc-ma ta có $2^{p-1} - 1 \mathrel{\vdots} p$.

Gọi $k$ là số tự nhiên bé nhất có tính chất là $2^k - 1 \mathrel{\vdots} p$. Rõ ràng $k \le p - 1 < p$. Ta chứng minh khi đó $n \mathrel{\vdots} k$. Thật vậy, nếu $n = kq + r$ với $0 < r < k$ thì

$$2^n - 1 = (2^k)^q \cdot 2^r - 1 = (mp + 1)^q \cdot 2^r - 1 = (m'p + 1) \cdot 2^r - 1.$$

Mà $2^n - 1 \mathrel{\vdots} p$ vì $p$ là ước của $n$ nên ta suy ra $2^r - 1 \mathrel{\vdots} p$ với $0 < r < k$ trái với cách chọn $k$.

Vậy $n \mathrel{\vdots} k$. Nhưng $k < p$ nên ta suy ra $n$ có ước số nguyên tố $< p$ trái với cách chọn $p$. Mâu thuẫn chứng tỏ không có $n$ nguyên $> 1$ để cho $2^n - 1 \mathrel{\vdots} n$.

---

Bạn đọc thân mến, trên đây các bạn đã làm quen với nguyên lý «Khởi đầu cực trị» qua 1 số bài toán cụ thể. Ta có thể nhận thấy rằng cũng giống như nguyên lý Đirichlê hay nguyên lý quy nạp toán học, nội dung của nguyên lý «Khởi đầu cực trị» rất đơn giản, nhưng cách vận dụng vào để giải các bài toán lại rất phong phú và đa dạng. Trong 1 số trường hợp, ta có thể thay phương pháp này bởi phép quy nạp hay phản chứng thông thường nhưng việc áp dụng nguyên lý «Khởi đầu cực trị» thường cho các lời giải ngắn và độc đáo hơn nhiều. Còn bây giờ mời các bạn thử sức với 1 số bài tập nhỏ sau đây:

**Bài tập 1.** Trên mặt phẳng cho $n$ điểm không cùng nằm trên 1 đường thẳng. Chứng minh rằng tồn tại một đường tròn đi qua 3 điểm mà không chứa điểm nào bên trong.

**Bài tập 2.** Sau một trận đấu vòng bóng bàn, mỗi đấu thủ được gọi tên những người thua mình và những người thua những người thua mình. Chứng minh rằng tồn tại ít nhất một đấu thủ được gọi tên tất cả mọi người còn lại.

**Bài tập 3.** Trong một phòng họp, biết rằng mỗi người đều quen với ít nhất 2 người. Chứng minh rằng có thể chọn ra 1 số người để xếp ngồi quanh một bàn tròn sao cho mỗi người đều ngồi giữa hai người mình quen.

**Bài tập 4.** Trên mặt phẳng cho $n$ điểm không có 3 điểm nào thẳng hàng. Trong đó có 1 số điểm tô màu đỏ, các điểm còn lại tô màu xanh. Mỗi điểm xanh được nối với ít nhất 1 điểm đỏ bởi một đoạn thẳng. Biết rằng không có điểm đỏ nào được nối với tất cả các điểm xanh. Chứng minh rằng luôn tồn tại 2 điểm xanh $A$ và $B$ và 2 điểm đỏ $X, Y$ sao cho $A$ được nối với $X$, $B$ được nối với $Y$ nhưng $A$ không được nối với $Y$ và $B$ không được nối với $X$.

**Bài tập 5.** Có $2n$ kỵ sĩ được nhà vua mời đến dự tiệc. Biết rằng mỗi kỵ sĩ đều quen với $\ge n$ người khác. Chứng minh rằng có thể xếp cả $2n$ kỵ sĩ quanh 1 bàn tròn sao cho mỗi người đều ngồi giữa 2 người mình quen.
