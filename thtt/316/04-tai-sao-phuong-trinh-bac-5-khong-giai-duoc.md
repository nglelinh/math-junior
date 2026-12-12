---
layout: thtt_article
title: "Tại sao phương trình bậc 5 không giải được?"
slug: "04-tai-sao-phuong-trinh-bac-5-khong-giai-duoc"
section: "Giới thiệu về toán học cao cấp"
author: "Phùng Hồ Hải (Viện Toán học)"
issue: 316
month: "10"
year: 2003
magazine_pages: "3–5"
pages: "3–5"
lang: vi
permalink: /thtt/316/04-tai-sao-phuong-trinh-bac-5-khong-giai-duoc/
---

Chúng ta đều biết phương trình bậc không quá 4 đều có thể giải được bằng căn thức tuy nhiên phương trình bậc 5 không phải luôn giải được bằng căn thức. Điều này đã được N. Abel, một nhà toán học Na Uy chứng minh đầu thế kỉ XIX. Sau đó một thời gian ngắn E. Galois, một nhà toán học Pháp đã đưa ra một phương pháp mới không những giải quyết trọn vẹn tính không giải được bằng căn thức của các phương trình bậc 5 tổng quát mà còn đưa ra một tiêu chuẩn cho biết khi nào một phương trình đa thức tổng quát giải được bằng căn thức.

Những ý tưởng của Galois vẫn còn được dùng đến tận ngày nay trong những lĩnh vực sâu sắc nhất của toán học.

Mục đích của bài viết này là giới thiệu cho các bạn học sinh phổ thông lí thuyết Galois trong việc giải phương trình đại số. Vì khuôn khổ bài báo nên nhiều mệnh đề được phát biểu dưới dạng bài tập.

### 1. Thế nào là giải phương trình đại số

*Giải một phương trình đại số bằng căn thức* là tìm cách biểu diễn các nghiệm của phương trình đó bằng một biểu thức đại số chỉ chứa các phép toán cộng, trừ, nhân, chia và khai căn của các hệ số của phương trình đó.

Trong lịch sử của toán học, việc giải phương trình luôn là động lực của sự phát triển. Đầu tiên cần phải nói đến số vô tỉ. Xét phương trình $x^2 - 2 = 0$. Nghiệm của phương trình này là $\sqrt{2}$. Ta biết $\sqrt{2}$ là một số vô tỉ. Tiếp theo ta xét phương trình $x^2 + 1 = 0$. Phương trình này không có nghiệm thực. Trong một thời gian dài người ta chỉ dừng ở đó. Tuy nhiên đến thế kỉ XVI khi giải phương trình bậc 3, người ta phát hiện ra rằng trong nhiều trường hợp nghiệm thực của phương trình này biểu diễn được trong dạng biểu thức mà dưới dấu căn bậc 2 có số âm. Từ đó người ta nghĩ đến việc coi $\sqrt{-1}$ là số, gọi nó là số ảo (tiếng Anh "imaginary" – tưởng tượng). Từ số ảo ta xây dựng các số phức. Thông thường tập các số phức được kí hiệu là $\mathbb{C}$ và được gọi là *trường số phức*. Thuật ngữ **trường số** dùng để chỉ một tập hợp số $T$ mà trên đó khi thực hiện các phép toán cộng, trừ, nhân, chia thì kết quả lại là số thuộc $T$.

Các ví dụ quen thuộc về trường số là trường số thực, kí hiệu là $\mathbb{R}$, trường số hữu tỉ, kí hiệu là $\mathbb{Q}$. Ta có thể xây dựng các ví dụ khác về trường số như sau. Xét tập hợp tất cả các số thực dạng $a + b\sqrt{2}$. Dễ dàng kiểm tra rằng tổng, hiệu, tích, thương (với mẫu số khác $0$) của các số có dạng như vậy lại là những số có dạng như vậy. Ta kết luận rằng tập hợp $\{a + b\sqrt{2} \mid a, b \in \mathbb{Q}\}$ là một trường, kí hiệu là $\mathbb{Q}[\sqrt{2}]$. Tương tự ta có thể thay $2$ bằng bất kì số không chính phương nào. Hơn thế nữa ta có thể thay các số dương bằng các số âm, chẳng hạn ta có trường số $\mathbb{Q}[\sqrt{-1}]$.

**Bài tập 1.** *Chứng minh rằng mỗi trường số chứa tập số tự nhiên luôn chứa trong nó tập các số hữu tỉ. Nói cách khác, tập các số hữu tỉ là trường số bé nhất (chứa tập số tự nhiên).*

Quay lại với phương trình $x^2 - 2 = 0$. Phương trình này không có nghiệm trong trường số hữu tỉ nhưng có nghiệm trong trường số $\mathbb{Q}[\sqrt{2}]$. Tương tự, phương trình $x^2 + 1 = 0$ không có nghiệm trong $\mathbb{R}$ nhưng có nghiệm trong $\mathbb{C}$. Vậy *bằng cách mở rộng một trường số ta có thể làm cho một đa thức với các hệ số thuộc trường đó có nghiệm*. Cuối thế kỉ XVIII K. Gauss đã chứng minh được rằng mọi đa thức đều có nghiệm trong trường số phức.

Tuy nhiên để một phương trình có nghiệm ta không nhất thiết phải mở rộng tới tận trường số phức. Xét phương trình $x^5 - 4x + 2 = 0$. Dễ thấy phương trình này có 3 nghiệm thực và 2 nghiệm phức là hai số phức liên hợp. Bằng cách tương tự như trên ta có thể mở rộng trường $\mathbb{Q}$ bởi một nghiệm $\alpha$ nào đó của phương trình $x^5 - 4x + 2 = 0$ và kí hiệu nó là $\mathbb{Q}[\alpha]$. Phát biểu một cách chính xác, $\mathbb{Q}[\alpha]$ được định nghĩa là *trường số nhỏ nhất trong $\mathbb{C}$ chứa $\mathbb{Q}$ và $\alpha$*. Một phần tử của $\mathbb{Q}[\alpha]$ được biểu diễn bằng một biểu thức đại số chỉ chứa các phép toán cộng, trừ, nhân, chia của $\alpha$ và các số hữu tỉ. Nói cách khác, chúng là các phân thức đại số với hệ số hữu tỉ theo $\alpha$.

**Bài tập 2.** *Chứng minh rằng $\mathbb{Q}[\alpha]$ với $\alpha$ là nghiệm của $x^5 - 4x + 2 = 0$ là tập hợp các số có dạng $a_1 + a_2\alpha + \dots + a_5\alpha^4$ trong đó $a_1, \dots, a_5 \in \mathbb{Q}$.*

Nói cách khác, các phần tử của $\mathbb{Q}[\alpha]$ là các đa thức theo $\alpha$ với hệ số hữu tỉ.

**Trường phân rã.** Ta biết rằng đa thức $x^5 - 4x + 2$ có 1 nghiệm $\alpha$ trong trường $K_1 = \mathbb{Q}[\alpha]$. Như vậy ta có thể chia $x^5 - 4x + 2$ cho $x - \alpha$ và thu được một đa thức bậc 4 mà hệ số của nó là các số thuộc $K_1$. Ta lặp lại quá trình như trên và sau nhiều nhất là 4 bước ta thu được các trường $K_4 \supseteq K_3 \supseteq K_2 \supseteq K_1 \supseteq \mathbb{Q}$ mà trong $K_4$ đa thức $x^5 - 4x + 2$ có đủ 5 nghiệm. Ngoài ra từ cách xây dựng ta thấy một phần tử của $K_4$ là các đa thức theo các biến là các nghiệm của đa thức $x^5 - 4x + 2$. Vậy $K_4$ là trường nhỏ nhất chứa các nghiệm của đa thức $P(x) = x^5 - 4x + 2$. $K_4$ được gọi là *mở rộng phân rã* của $\mathbb{Q}$ bởi đa thức $P(x)$ với hệ số hữu tỉ.

### 2. Nhóm các tự đẳng cấu của trường

Cho $K$ và $L$ là hai trường số. Một ánh xạ $f$ từ $K$ vào $L$ được gọi là một **đồng cấu trường** nếu nó thỏa mãn $f(1) = 1$, $f(x + y) = f(x) + f(y)$ và $f(xy) = f(x)f(y)$. Dễ thấy ánh xạ đồng nhất luôn là một đồng cấu trường. Từ định nghĩa của đồng cấu trường, ta có $f(n) = n \cdot f(1) = n$, từ đó $f(m/n) = m/n$. Vậy một đồng cấu của hai trường số chứa tập số tự nhiên luôn biến tập số hữu tỉ $\mathbb{Q}$ thành $\mathbb{Q}$.

Một đồng cấu của các trường số luôn là đơn ánh. Thật vậy, nếu $f : K \to L$ là một đồng cấu trường và $f(a) = f(b)$ với $a \ne b$, thì $f(a - b) = f(a) - f(b) = 0$ mà $a - b \ne 0$, nên $f(1) = f\!\left(\dfrac{1}{a - b}\right) \cdot f(a - b) = 0$ mâu thuẫn với định nghĩa của đồng cấu trường.

Đồng cấu trường $f : K \to K$ gọi là *tự đồng cấu trường*.

Một đồng cấu trường số đồng thời là một song ánh được gọi là **một đẳng cấu trường**. Khi đó, ánh xạ ngược cũng là một đẳng cấu trường (tại sao? bạn đọc tự chứng minh).

**Ví dụ 1.**
- *Ánh xạ $z \mapsto \bar{z}$ biến một số phức thành số liên hợp với nó là một tự đẳng cấu trường các số phức.*
- *Ánh xạ $a + b\sqrt{2} \mapsto a - b\sqrt{2}$ là một tự đẳng cấu của trường $\mathbb{Q}[\sqrt{2}]$.*

Hai ví dụ này là một trường hợp đặc biệt của bài tập dưới đây (dựa vào BT 1 để giải):

**Bài tập 3.** *Cho $P(x)$ là một đa thức bất khả quy trên trường $\mathbb{Q}$. Giả sử $\alpha_1$ và $\alpha_2$ là 2 nghiệm khác nhau của $P(x)$. Chứng minh rằng tồn tại duy nhất đồng cấu trường $\mathbb{Q}[\alpha_1] \to \mathbb{Q}[\alpha_2]$ biến $\alpha_1 \mapsto \alpha_2$ và đồng cấu này là một đẳng cấu.*

**Nhận xét.** Bài tập trên cho phép ta xây dựng các đồng cấu trường không tầm thường. Bằng cách xét hai nghiệm phân biệt của đa thức bất khả quy $P(x)$ ta có một đồng cấu trường $\mathbb{Q}[\alpha_1] \to \mathbb{C}$, trong đó $\alpha_1 \mapsto \alpha_2$. Ta gọi đồng cấu này là một mở rộng của đồng cấu tầm thường nhúng trường $\mathbb{Q}$ vào trường $\mathbb{C}$.

**Cấu trúc nhóm.** Tập hợp các tự đẳng cấu của một trường có các tính chất sau đây: nếu $g$ và $f$ là hai đẳng cấu thì tích $g \circ f$ (thực hiện $f$ rồi đến $g$) lại là một đẳng cấu, ánh xạ nghịch đảo của một tự đẳng cấu cũng là một tự đẳng cấu. Ta gọi một tập như vậy là một nhóm. Nhóm $G$ các tự đẳng cấu của trường $K$ được gọi là *nhóm Galois của $K$ trên $\mathbb{Q}$*. Ta có thể mở rộng khái niệm này bằng cách thay $\mathbb{Q}$ bởi một trường bất kì.

**Ví dụ 2.** *Trong các mở rộng ở ví dụ 1, các nhóm Galois tương ứng có 2 phần tử $G = \{e, f\}$, ánh xạ đồng nhất $e$ và một ánh xạ $f$ có tính chất bình phương của nó là ánh xạ đồng nhất, nghĩa là $f^2 = f \circ f = e$.*

Bây giờ ta xét trường hợp $K$ là một mở rộng phân rã của $\mathbb{Q}$ bởi đa thức $P(x)$ với hệ số hữu tỉ nhưng không có nghiệm hữu tỉ. Ta nhận thấy rằng các tự đồng cấu của $K$ không làm thay đổi đa thức $P(x)$ vì các hệ số của đa thức này là các số hữu tỉ. Từ đó nếu $f$ là một tự đồng cấu của $K$ và $\alpha_1$ là một nghiệm của $P(x)$ thì $\alpha_2 = f(\alpha_1)$ lại là một nghiệm của $P(x)$. Mặt khác, một đồng cấu trường luôn là một đơn ánh, vậy các tự đồng cấu của $K$ sẽ hoán vị các nghiệm của đa thức $P(x)$. Ta đã biết rằng các phần tử của $K$ là đa thức theo các biến là nghiệm của $P(x)$. Vậy, một tự đồng cấu của $K$ là một đẳng cấu và được xác định một cách duy nhất bởi một hoán vị các nghiệm của $P(x)$.

Tuy nhiên không phải mọi hoán vị của các nghiệm của $P(x)$ đều cho một tự đẳng cấu của trường $K$. Ta nói nhóm $G$ các tự đẳng cấu của $K$ là *một nhóm con* của nhóm các hoán vị của các nghiệm của $P(x)$. Nói chung $G$ có thể bằng hoặc thực sự nhỏ hơn nhóm các hoán vị của các nghiệm.

Nhóm Galois của một đa thức chứa tất cả những thông tin cần thiết về tính giải được của đa thức này. Trước hết ta hãy tìm hiểu một số thông tin về nhóm Galois.

Theo Bài tập 3 ta có thể coi đẳng cấu $\mathbb{Q}[\alpha_1] \to \mathbb{Q}[\alpha_2]$ như là một đồng cấu từ trường $\mathbb{Q}[\alpha_1]$ vào trường số phức $\mathbb{C}$. Dựa vào nhận xét sau Bài tập 3 khi thay trường $\mathbb{Q}$ bởi trường $\mathbb{Q}[\alpha_1]$, ta có thể tiếp tục mở rộng đồng cấu đã có từ $\mathbb{Q}[\alpha_1] \to \mathbb{C}$ để cuối cùng thu được một đồng cấu từ trường phân rã $K$ bởi $P(x)$ vào $\mathbb{C}$.

**Định lí 1.** *Cho $K$ là trường phân rã của $\mathbb{Q}$ bởi đa thức $P(x)$ với hệ số hữu tỉ. Gọi $G$ là nhóm Galois bởi mở rộng này. Nếu $a \in K$ thỏa mãn $f(a) = a$ với mọi $f \in G$ thì $a$ là số hữu tỉ.*

*Chứng minh.* Dễ thấy mọi số hữu tỉ đều bất biến với các tự đẳng cấu của $K$. Ngược lại, xét $a \in K$ là một số vô tỉ, ta chứng minh rằng tồn tại một đẳng cấu của $K$ không biến $a$ thành $a$.

Theo giả thiết $a$ biểu diễn được dưới dạng một đa thức theo các nghiệm của $P(x)$ và do đó là nghiệm của một đa thức bất khả quy $Q(x)$ bậc lớn hơn $1$ với hệ số hữu tỉ. Giả sử $b$ là một nghiệm khác của $Q(x)$. Khi đó ta có một đẳng cấu trường $\mathbb{Q}[a] \to \mathbb{Q}[b]$ biến $a$ thành $b$. Theo lí luận ở trên đồng cấu này có thể mở rộng thành một đồng cấu từ $K$ vào $\mathbb{C}$. Cũng theo trên, đồng cấu này có ảnh trùng với $K$, nghĩa là tồn tại một tự đẳng cấu của $K$ biến $a$ thành $b$ mà $b \ne a$.

### 3. Thế nào là giải phương trình bằng căn thức

Nếu đa thức có hệ số hữu tỉ, ta cần biểu diễn nghiệm của nó qua các số hữu tỉ bằng 5 phép toán nói trên. Rõ ràng, ngoài phép toán lấy căn thức, các phép toán cộng, trừ, nhân, chia là *đóng* đối với một trường nghĩa là kết quả các phép toán trên các phần tử của trường lại là phần tử của trường (theo định nghĩa của trường).

Xét một trường số $K$. Phép lấy căn một phần tử của trường nói chung không đóng đối với trường đó. Ngoài ra giá trị của căn không được xác định duy nhất. Ví dụ căn bậc $n$ của số $1$ trên trường số phức là $n$ số phức mà ta sẽ kí hiệu là $\xi_0 = 1, \xi_1, \dots, \xi_{n-1}$, lúc đó $\xi_i^n = 1$ với $i = 0, 1, \dots, n - 1$.

Ta sẽ mở rộng $\mathbb{Q}$ thành một trường $T$ mà trong đó số $1$ có đầy đủ tất cả các căn ở bậc $n$. Lúc đó mở rộng $T$ bởi căn bậc $n$ (là $\alpha$) của một phần tử $a$ nào đó của $T$ ($a = \alpha^n$) chứa tất cả các căn khác của $a$ vì chứa $\alpha = \alpha\xi_0, \alpha\xi_1, \dots, \alpha\xi_{n-1}$.

Chú ý rằng mở rộng này nhỏ hơn $\mathbb{C}$ vì ta bắt đầu với $\mathbb{Q}$ chứ không phải với $\mathbb{R}$.

Cho một trường số $K$. Ta nói $L$ là *mở rộng căn* (bậc $n$) của $K$ nếu $L$ nhận được bằng cách thêm vào $K$ căn (bậc $n$) của một phần tử nào đó trong $K$. Một biểu thức đại số có chứa căn thức sẽ là thương của tổng các căn thức (với hệ số) mà trong mỗi căn thức lại là một biểu thức đại số có chứa căn thức khác. Như vậy nếu mở rộng căn liên tiếp $T = T_0 \subset T_1 \subset T_2 \subset \dots \subset T_n$ thì một biểu thức đại số có chứa căn thức của các phần tử thuộc trường $T$ sẽ nằm trong một mở rộng $T_i$ nào đó.

Như vậy ta có thể kết luận: *một phương trình trên trường $T$ giải được bằng căn thức nếu tồn tại một dãy liên tiếp các mở rộng căn của $T$ là $T = T_0 \subset T_1 \subset T_2 \subset \dots \subset T_n$ sao cho $T_n$ chứa mọi nghiệm của phương trình đó.*

Ngoài ra ta luôn có thể bổ sung dãy mở rộng căn trên thành một dãy mở rộng căn mà trường cuối cùng là một mở rộng phân rã của $T$. Như vậy, nếu một đa thức hệ số hữu tỉ có trường phân rã không nằm trong bất kì một mở rộng căn nào của $T$ thì nghiệm của đa thức đó không biểu diễn được bằng căn thức.

*(Kỳ sau đăng tiếp)*
