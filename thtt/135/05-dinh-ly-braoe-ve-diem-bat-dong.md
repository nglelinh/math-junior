---
layout: thtt_article
title: "Định lý Braoe về điểm bất động"
slug: "05-dinh-ly-braoe-ve-diem-bat-dong"
section: "Tìm hiểu toán học hiện đại"
author: "Hoàng Đức Tân"
issue: 135
month: "1–2"
year: 1984
magazine_pages: "11–13"
lang: vi
permalink: /thtt/135/05-dinh-ly-braoe-ve-diem-bat-dong/
---

Trong phạm vi bài báo này, chúng tôi xin giới thiệu với bạn đọc báo *Toán học và Tuổi trẻ* một định lý nổi tiếng, mà nó có rất nhiều ứng dụng trong toán học. Trước hết, chúng ta hãy làm quen với một số khái niệm cần thiết:

1. Một *ánh xạ* từ hình $A$ vào hình $A'$ là quy luật mà theo đó mỗi một điểm $m$ của hình $A$ được ứng với một điểm $m'$ xác định của hình $A'$. Điểm $m'$ được gọi là *ảnh* của $m$, còn $m$ được gọi là *tạo ảnh* của $m'$.
2. Ánh xạ hình $A$ vào hình $A'$ được gọi là *liên tục* tại điểm $m \in A$, nếu như một tập hợp điểm bất kỳ của $A$ chứa các điểm khá gần điểm $m$ được chuyển thành tập hợp điểm của hình $A'$ cũng chứa các điểm khá gần điểm $m'$. Một ánh xạ toàn bộ hình $A$ vào hình $A'$ được gọi là liên tục, nếu như nó liên tục tại mọi điểm của hình $A$.

Xét một ví dụ minh họa cho khái niệm 2. Có một vòng dây cao su $(\text{I})$ chứa điểm $m$, và bộ phận $B$ (phần gạch gạch) là gần điểm $m$. Ánh xạ là một phép biến dạng vòng dây $(\text{I})$. Phép biến đổi từ $(\text{I})$ sang $(\text{III})$ là liên tục tại $m$ (vì sau phép biến dạng thì tập $B'$ vẫn gần $m'$), còn phép biến đổi từ $(\text{I})$ sang $(\text{II})$ là không liên tục tại $m$ (vì sau phép biến dạng đó vòng dây cao su $(\text{I})$ đã bị đứt tại điểm $m$ và do đó tập hợp $B'$ không còn gần điểm $m'$ nữa).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/135/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1: Minh họa phép biến dạng liên tục (I sang III) và không liên tục (I sang II) của vòng dây cao su">
  <figcaption>Hình 1</figcaption>
</figure>

Sau đây ta sẽ xét tới một kết quả quan trọng của giải tích toán học.

## Bổ đề Vaiectrass

Giả sử ứng với mỗi điểm của miền hữu hạn $\Omega$ nào đó của mặt phẳng, kể cả biên của miền $\Omega$ (chẳng hạn, một hình tròn) có một đại lượng $f$ nào đấy hoàn toàn xác định và thêm nữa là nếu ta lấy một điểm $a$ bất kỳ trong số các điểm của miền $\Omega$ thì dù cho $\eta$ là một số dương nhỏ thế nào đi chăng nữa ta vẫn tìm được một số $\varepsilon > 0$ khá bé sao cho hiệu số hai giá trị của $f$ tại các điểm $a$ và $b$ ($\in \Omega$) bất kỳ sát với $a$ một khoảng cách $\varepsilon$, về giá trị tuyệt đối là thỏa mãn điều kiện: $|f_a - f_b| < \eta$ (ở đây ký hiệu $f_x$ là giá trị của $f$ tại điểm $x$). Khi đó ta sẽ nói rằng đại lượng $f$ là hàm liên tục của các điểm trong miền kín $\Omega$. Với khái niệm đó, Vaiectrass đã kết luận rằng:

**Bổ đề.** *Nếu trên $\Omega$ đại lượng $f$ khắp nơi không âm và trên $\Omega$, $f$ là tùy ý bé thì thế nào cũng tồn tại một điểm $a \in \Omega$ mà tại đó $f$ đúng bằng $0$.*

*Chứng minh.* Vì $\Omega$ là miền hữu hạn, kín nên ta có thể phủ được $\Omega$ bởi một hình vuông nào đó. Ta chia hình vuông đó thành $4$ hình vuông con bằng nhau (xem hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/135/figures/fig-05-h2.svg' | relative_url }}" alt="Hình 2: Phủ miền kín Omega bằng hình vuông và chia nhỏ liên tiếp hội tụ về điểm b">
  <figcaption>Hình 2</figcaption>
</figure>

Thế nào cũng có một trong các hình vuông con chứa các điểm thuộc $\Omega$ mà tại đó $f$ là bé tùy ý, bởi vì nếu không có các điểm như vậy ở mỗi trong các hình vuông con thì chúng sẽ không tồn tại trên cả hình vuông to và vì thế trong cả miền $\Omega$ và điều đó là trái với giả thiết. Bây giờ ta lấy một cái nào đó trong các hình vuông con mà có chứa các điểm như vậy và ta lại chia nó thành $4$ hình vuông con bằng nhau nhỏ hơn nữa v.v... Và như vậy là ta nhận được một dãy vô hạn các hình vuông con ngày càng bé dần đi, và mỗi hình vuông con là được chứa trong tất cả các hình vuông trước nó và mỗi hình vuông trong dãy đều chứa những điểm mà tại đó $f$ là tùy ý bé. Dãy các hình vuông này sẽ thu dần về điểm $b$ của miền $\Omega$.

Ta sẽ chứng minh rằng tại điểm $b$ thì $f = 0$. Thật thế, vì $b \in \Omega$ nên tại $b$ thì $f_b$ hoàn toàn xác định, theo giả thiết $f_b \ge 0$ (vì $f$ khắp nơi không âm trên $\Omega$). Giả sử rằng $f_b > 0$. Khi đó theo lập luận ở trên trong một hình vuông rất bé chứa điểm $b$ sẽ có những điểm mà tại đó $f$ là tùy ý bé, giả sử một điểm trong số các điểm đó là $c \in \Omega$ sao cho $f_c = \frac{1}{2}f_b$ chẳng hạn, khi đó $|f_b - f_c| = \frac{1}{2}f_b > 0$ là một số dương xác định, không phải bé tùy ý và điều đó là mâu thuẫn với tính chất liên tục của hàm $f$ trên các điểm của miền kín $\Omega$. Vì thế mà ta phải có $f_b = 0$.

Bổ đề được chứng minh xong.

## Định lý Braoe (năm 1913)

Bây giờ ta sẽ chứng minh định lý nổi tiếng của Braoe.

**Định lý Braoe (năm 1913).** *Khi ánh xạ liên tục tập hợp tất cả các điểm của hình tròn (gồm cả các điểm ở trên biên) lên các điểm của cả hình tròn hoặc một phần của hình tròn, thế nào cũng có một điểm ở nguyên chỗ cũ, tức là được ánh xạ lên chính nó (hình 3).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/135/figures/fig-05-h3.svg' | relative_url }}" alt="Hình 3: Minh họa các vectơ dịch chuyển mm', pp', nn' trên các đường tròn đồng tâm tâm O và điểm bất động b">
  <figcaption>Hình 3</figcaption>
</figure>

*Chứng minh.* Giả sử $m$ là các điểm của hình tròn và $m'$ là các ảnh của chúng. Ta xét các vectơ dời chỗ $\overrightarrow{mm'}$. Nếu chúng ta chứng minh được rằng trong số các vectơ $\overrightarrow{mm'}$ có những vectơ ngắn tùy ý thì định lý Braoe được chứng minh. Thật vậy, do tính chất liên tục của ánh xạ mà chiều dài của các vectơ $\overrightarrow{mm'}$ thay đổi một cách liên tục khi các điểm $m$ chuyển động liên tục trong hình tròn (bởi vì khi đó cả điểm $m'$ cũng di chuyển liên tục). Ứng với mỗi điểm $m$ ta cho độ dài $f$ của vectơ dịch chuyển $\overrightarrow{mm'}$. Ta thấy giống như trường hợp của bổ đề Vaiectrass: $f$ là hàm liên tục của điểm $m$, mọi $f$ đều không âm và có những $f$ tùy ý bé. Khi đó sẽ tồn tại điểm $b$ mà ứng với nó $f = 0$, tức là độ dài của $\overrightarrow{mm'}$ bằng $0$. Và vì thế trong phép ánh xạ mà ta xét điểm $b$ được ánh xạ lên chính nó và định lý đã được chứng minh xong.

Vậy ta phải chứng minh: trong số các vectơ $\overrightarrow{mm'}$ có những vectơ ngắn tùy ý. Điều đó tức là phải chứng minh rằng: chiều dài của tất cả các vectơ $\overrightarrow{mm'}$ không thể lớn hơn bất kỳ một hằng số dương $\varepsilon$ nào là đủ. Giả sử ta có điều trái lại, tức là tất cả các vectơ $\overrightarrow{mm'}$ đó đều có chiều dài lớn hơn $\varepsilon$. Ta chứng minh rằng điều này là không thể xảy ra được.

Ta cho điểm $m$ đi một vòng trên vòng tròn biên của hình tròn. Vectơ $\overrightarrow{mm'}$ sẽ đi từ điểm $m$ tới điểm $m'$ nào đó thuộc hình tròn, tức là lúc nào đó cũng nằm về một phía của tiếp tuyến với đường tròn tại điểm $m$ mà cả hình tròn cũng nằm về phía đó. Do đó khi $m$ đi vòng quanh như vậy trên đường tròn của hình tròn thì vectơ $\overrightarrow{mm'}$ (có độ dài không nhỏ thua $\varepsilon$), góc của nó hợp với tiếp tuyến sẽ biến đổi một cách liên tục và cho tới khi nó trở về tới vị trí ban đầu thì nó đã quay tất cả là $360^\circ$.

Vẫn quan sát trên hình 3. Bây giờ ta cho điểm $m$ đi vòng trên đường tròn đồng tâm mà bán kính của nó bé hơn bán kính đường tròn rất ít.

Gọi $p$ là điểm nằm trên đường tròn trước sao cho $p, n$ và tâm $O$ của hình tròn là thẳng hàng. Khi đó do tính chất liên tục của ánh xạ (và do độ dài của vectơ dịch chuyển không nhỏ thua $\varepsilon$) mà góc của vectơ $\overrightarrow{nn'}$ hợp với $\overrightarrow{pp'}$ tương ứng sẽ thay đổi một cách liên tục và rất ít (do $p$ và $n$ rất gần nhau), và do đó tức là khi trở về vị trí ban đầu thì $\overrightarrow{nn'}$ đã quay một góc $360^\circ$. Chuyển liên tiếp như vậy sang các vòng tròn đồng tâm liền gần và bé hơn, ta cũng thấy rằng những vectơ ứng với điểm $n$ sau khi đi đủ một vòng sẽ quay một góc $360^\circ$.

Thêm nữa, nếu xung quanh tâm của hình tròn ta lấy một đường tròn rất bé (bán kính nhỏ hơn $\varepsilon$ rất nhiều) thì khi điểm $n$ đi một vòng trên đường tròn này rõ ràng nó được quay một góc bằng $0$, bởi vì điểm gốc $n$ của nó luôn luôn nằm trên vòng tròn bé nhỏ này và do độ dài vectơ dịch chuyển $\overrightarrow{nn'}$ không nhỏ thua $\varepsilon$ nên đầu mút của nó nằm trong một miền rất bé ở phía bên ngoài của vòng tròn bé nhỏ đó.

Đó là điều mâu thuẫn. Vì thế các độ dài $f$ của tất cả các vectơ dịch chuyển không thể lớn hơn hằng số $\varepsilon > 0$ bất kỳ được. Tức là trong chúng có những vectơ ngắn tùy ý. Chính vì thế mà định lý Braoe đã được chứng minh.

Định lý Braoe đã cho ta một kết luận kỳ diệu về tính chất hình học, nếu bạn đọc coi hình tròn là một màng cao su và ánh xạ liên tục là phép biến dạng liên tục màng cao su đó (màng cao su không có những lỗ thủng) một cách tùy tiện miễn là không được làm rách màng hay làm chúng dính lại, khi đó vẫn có kết luận của định lý (chú ý là màng cao su và cả phép biến dạng là phải làm trên cùng một mặt phẳng).

Có rất nhiều cách chứng minh cho định lý kỳ lạ này, song có lẽ cách chứng minh giới thiệu ở đây là đơn giản và dễ hiểu nhất.
