---
layout: thtt_article
title: "Tại sao phương trình bậc 5 không giải được? (Tiếp theo kì trước)"
slug: "06-tai-sao-phuong-trinh-bac-5-khong-giai-duoc-tiep"
section: "Giới thiệu về toán học cao cấp"
author: "Phùng Hồ Hải (Viện Toán học)"
issue: 317
month: "11"
year: 2003
magazine_pages: "6–9"
pages: "6–9"
lang: vi
permalink: /thtt/317/06-tai-sao-phuong-trinh-bac-5-khong-giai-duoc-tiep/
---

### 4. Nhóm Galois của mở rộng căn

Xét $K$ là một trường số chứa trường số $T$, với $T$ là trường chứa trường số hữu tỉ $\mathbb{Q}$ và chứa tất cả các căn bậc $n$ của $1$. Giả thiết $n$ là một số nguyên tố và $a$ là một phần tử của $K$ sao cho căn bậc $n$ của nó không nằm trong $K$ (như vậy mọi căn bậc $n$ của nó đều không nằm trong $K$). Ta muốn tìm nhóm Galois của $K[\sqrt[n]{a}]$.

Gọi $\xi_0 = 1, \xi_1, \ldots, \xi_{n-1}$ là các căn bậc $n$ của $1$ với phép toán $\xi_i \cdot \xi_j = \xi_t$, trong đó $t \equiv i + j \pmod{n}$. Cố định $\alpha$ là một căn bậc $n$ của $a$. Khi đó các căn khác của $a$ là $\alpha_1 = \xi_1 \cdot \alpha$, $\alpha_2 = \xi_2 \cdot \alpha$, …, $\alpha_{n-1} = \xi_{n-1} \cdot \alpha$. Một tự đẳng cấu $g$ của $K[\sqrt[n]{a}]$, bảo toàn $K$ biến $\xi_i$ thành $\xi_i$ và biến $\alpha$ thành một căn bậc $n$ khác của $a$, chẳng hạn $g(\alpha) = \alpha_i = \xi_i \cdot \alpha$. Vì $K$ bất biến với $g$ nên $g(\xi_j \cdot \alpha) = g(\xi_j) \cdot g(\alpha) = \xi_j \cdot g(\alpha) = \xi_t \cdot \alpha$ với $t \equiv i + j \pmod{n}$. Vậy $g$ được xác định duy nhất bởi giá trị của nó tại $\alpha$. Nghĩa là có không quá $n$ tự đẳng cấu của $K[\alpha]$ bảo toàn $K$. Định lí dưới đây khẳng định rằng có đúng $n$ tự đẳng cấu.

**Định lí 2.** *Cho $n$ là một số nguyên tố và $K$ chứa $T$. Giả sử số $a$ trong $K$ mà $a$ không có căn bậc $n$ trong $K$. Khi đó đa thức $x^n - a$ là bất khả quy trên $K$.*

*Chứng minh.* Giả sử $\alpha_1$ là một căn bậc $n$ của $a$ và $P(x)$ là đa thức tối thiểu (bậc nhỏ nhất và hệ số bậc cao nhất là $1$) trong $K[x]$ nhận $\alpha_1$ làm nghiệm, như vậy $P(x)$ là bất khả quy và là ước của $x^n - a$. Kí hiệu $\alpha_2, \alpha_3, \ldots, \alpha_t$ ($t \le n$) là các nghiệm khác của $P(x)$, chúng đều là căn của $a$. Theo giả thiết hệ số của $P(x)$ nằm trong $K$, như vậy, tích các phần tử $\alpha_1, \alpha_2, \ldots, \alpha_t$ nằm trong $K$. Nếu $t < n$ thì theo trên, tích các phần tử này có dạng $\xi_j \alpha_1^d k$ với $k \in K$ (trong đó $d = t$). Từ đó $\alpha_1^d$ nằm trong $K$. Vì $d$ và $n$ nguyên tố cùng nhau nên có nghiệm nguyên $x, y$ thỏa mãn $nx + dy = 1$, suy ra $\alpha_1$ nằm trong $K$, mâu thuẫn với giả thiết. Vậy $t = n$, suy ra $P(x) = x^n - a$.

Như vậy nhóm Galois của mở rộng $K \subset K[\sqrt[n]{a}]$ có $n$ phần tử là $g_1, \ldots, g_{n-1}, g_n = g_0$, trong đó $g_i$ là ánh xạ biến $\alpha$ thành $\alpha_i = \xi_i \cdot \alpha$. Ta dễ dàng thấy $g_i = (g_1)^i$. Ta nói $g_1$ là *phần tử sinh* (sinh ra các phần tử khác) của nhóm.

Một nhóm $G$ trong đó tồn tại một phần tử sinh ra tất cả các phần tử khác được gọi là *nhóm xiclic*. Các nhóm xiclic có thể được mô tả rất cụ thể. Giả sử $a$ là một phần tử sinh của nó. Theo giả thiết các phần tử của $G$ có dạng $a^k$ với $k \in \mathbb{Z}$. Gọi $k$ là số nguyên dương nhỏ nhất để $a^k = e$ là phần tử đơn vị. Khi đó tập hợp $e, a, a^2, \ldots, a^{k-1}$ là tất cả các phần tử khác nhau của $G$, ta kết luận $k = n$. Như vậy $G$ có thể cho tương ứng với nhóm các lớp đồng dư theo môđun $n$. Phần tử đơn vị được ứng với lớp $0 \pmod{n}$, phần tử sinh $a$ được ứng với lớp $1 \pmod{n}$, phần tử $a^k$ được ứng với lớp $k \pmod{n}$. Nhóm này thường được kí hiệu là $\mathbb{Z}_n$.

### 5. Mở rộng chuẩn tắc và định lí cơ bản của lí thuyết Galois

Một mở rộng $K$ của trường $L$ được gọi là *chuẩn tắc* nếu mọi phần tử của $K$ là nghiệm của một đa thức nào đó với hệ số trong $L$ và mọi đa thức trên $L$ có nghiệm trong $K$ thì có tất cả các nghiệm trong $K$. Theo mục 2, các mở rộng phân rã là mở rộng chuẩn tắc. Đặc biệt, các mở rộng căn bậc $n$ của một trường chứa $T$ (chứa các căn bậc $n$ của $1$) là mở rộng chuẩn tắc.

Từ định nghĩa ta thấy, nếu $K$ là một mở rộng chuẩn tắc của $M$ và $L$ là một trường số chứa $M$ mà nằm trong $K$ thì $K$ cũng là mở rộng chuẩn tắc của $L$. Tuy nhiên, nếu $M \subset L$, $L \subset K$ là các mở rộng chuẩn tắc thì $K$ không nhất thiết là mở rộng chuẩn tắc của $M$. Ví dụ: $\mathbb{Q} \subset \mathbb{Q}[\sqrt{2}] \subset (\mathbb{Q}[\sqrt{2}])[\sqrt{\sqrt{2}}]$ là một dãy các mở rộng chuẩn tắc nhưng $\mathbb{Q} \subset (\mathbb{Q}[\sqrt{2}])[\sqrt{\sqrt{2}}]$ không là mở rộng chuẩn tắc — mở rộng này không chứa các căn bậc $4$ ảo của $2$.

Giả sử $K$ là mở rộng chuẩn tắc của $L$. Khi đó với các lí luận như trong mục 2 ta thấy một đồng cấu từ $K$ vào $\mathbb{C}$, biến các phần tử của $L$ vào chính nó, phải có ảnh trùng với $K$. Như vậy, ta có thể xét nhóm $H$ bao gồm các tự đẳng cấu của $K$ mà bảo toàn các phần tử của $L$. Tương tự như định lí 1 ta có thể chứng minh rằng $L$ trùng với tập tất cả các phần tử $a$ của $K$ bất biến đối với các ánh xạ $g$ trong $H$, nghĩa là $g \in H \Leftrightarrow g(a) \in L$ với mọi $a \in L$. Vậy, ta có định lí sau đây:

**Định lí 3.** *Cho $K$ là một mở rộng chuẩn tắc của trường $\mathbb{Q}$ và kí hiệu $G$ là nhóm Galois của mở rộng này. Khi đó tồn tại một tương ứng 1–1 giữa tập hợp các nhóm con của $G$ và tập hợp các mở rộng của $\mathbb{Q}$ nằm trong $K$.*

*Chú ý.* Dễ thấy rằng tương ứng này đảo ngược các quan hệ bao hàm: nếu $L \subset L'$ thì $H \supset H'$.

Giả thiết nhóm con $H$ của $G$ tương ứng với một mở rộng chuẩn tắc $L$ của $\mathbb{Q}$ và gọi $J$ là nhóm Galois của mở rộng $\mathbb{Q} \subset L$. Mỗi một tự đẳng cấu của $K$ có thể được coi như một đồng cấu $K \to \mathbb{C}$ và khi hạn chế lên $L$ cho ta một đồng cấu $L \to \mathbb{C}$. Theo giả thiết $L$ là mở rộng chuẩn tắc của $\mathbb{Q}$ nên ảnh của nó qua đồng cấu trên trùng với chính nó. Ta kết luận, mọi tự đẳng cấu của $K$ khi hạn chế lên $L$ là một tự đẳng cấu của $L$. Từ đó ta có một ánh xạ $f$ từ $G$ vào $J$.

Ánh xạ $f$ này thỏa mãn tính chất: tích của hai phần tử trong $G$ được ánh xạ vào tích của hai phần tử trong $J$ và nghịch đảo của một phần tử trong $G$ được ánh xạ vào nghịch đảo của ảnh của nó trong $J$. Một ánh xạ thỏa mãn hai tính chất nêu trên được gọi là một *đồng cấu nhóm*.

Mặt khác, như trong mục 2, ta đã biết rằng mọi tự đồng cấu của $K$ ($K$ là mở rộng chuẩn tắc của $\mathbb{Q}$) có thể được xây dựng thành một tự đẳng cấu của $K$. Vậy đồng cấu trên là một toàn ánh. Vì các phần tử của $H$ bảo toàn các phần tử của $L$ nên đồng cấu $f$ biến các phần tử của $H$ vào phần tử đơn vị của $J$ (nghĩa là ánh xạ đồng nhất trên $L$). Điều ngược lại cũng đúng, một phần tử của $G$ được ánh xạ vào đơn vị của $J$ nếu hạn chế của nó lên $L$ là ánh xạ đồng nhất, nghĩa là phần tử đó thuộc $H$. Nhóm $J$ với tính chất này được gọi là *nhóm thương* của nhóm $G$ theo nhóm con $H$.

*Chú ý.* Không phải với mọi nhóm con của $G$ đều tồn tại nhóm thương, trong cách xây dựng trên ta chỉ xét các nhóm con ứng với các mở rộng chuẩn tắc của $\mathbb{Q}$. Các nhóm con mà đối với nó tồn tại nhóm thương được gọi là *nhóm con chuẩn tắc*. Có thể chứng minh rằng trong tương ứng xác định ở định lí 3, các mở rộng chuẩn tắc của $\mathbb{Q}$ tương ứng với các nhóm con chuẩn tắc.

### 6. Phương trình giải được bằng căn thức

Ta sẽ áp dụng định lí 3 để đưa ra một dấu hiệu cho biết phương trình nào giải được bằng căn thức.

Xét một đa thức bất khả quy $P(x)$ bậc $n$ trên trường $T$ chứa các căn bậc $n$ của $1$. Giả thiết một nghiệm nào đó của đa thức này biểu diễn được bằng căn thức qua các phần tử của $T$. Khi đó tồn tại một dãy các mở rộng căn $T = T_0 \subset T_1 \subset \cdots \subset T_n$ sao cho $T_n$ chứa mọi nghiệm của $P(x)$. Điều ngược lại tất nhiên cũng đúng.

Về nguyên tắc, $T_n$ không phải là một mở rộng chuẩn tắc của $T$. Tuy nhiên ta có thể mở rộng dãy trên để trường cuối cùng của nó là một mở rộng chuẩn tắc của $T$. Trước tiên $T_1$ là mở rộng chuẩn tắc của $T$. Sau khi mở rộng $T_1$ thành $T_2$ bằng cách thêm một căn của một phần tử $a$ nào đó trong $T_1$, ta có thể tiếp tục mở rộng $T_2$ bằng cách thêm các căn của các "phần tử liên hợp" với $a$ trong $T_1$. Sau khi đã thêm hết tất cả các căn này ta thu được một mở rộng chuẩn tắc mới $T_{i_2}$ của $T$. Tiếp tục quá trình này ta thu được một dãy các mở rộng với mở rộng cuối cùng $T_{i_n}$ chứa $T_n$ và là một mở rộng chuẩn tắc của $T$. Như vậy đa thức $P(x)$ phân rã trong trường $T_{i_n}$.

Tóm lại, ta có thể giả thiết tồn tại một dãy các mở rộng căn $T = T_0 \subset T_1 \subset \cdots \subset T_n$ sao cho $T_n$ là chuẩn tắc trên $T$ và $P(x)$ phân rã trong trường này. Kí hiệu $G_i$ là nhóm Galois của mở rộng $T_i \subset T_n$ và $H_i$ là nhóm Galois của mở rộng $T_i \subset T_{i+1}$ ($i = 0, 1, \ldots, n - 1$). Như vậy ta có một dãy các nhóm con lồng nhau của $G_0$: $G_0 \supset G_1 \supset \cdots \supset G_{n-1}$ thỏa mãn $G_i$ là chuẩn tắc trong $G_{i+1}$ (tức $G_{i+1}$ là chuẩn tắc trong $G_i$) và $H_i$ là nhóm thương của $G_i$ theo $G_{i+1}$. Theo giả thiết các $H_i$ là nhóm xiclic. Nhóm $G$ thỏa mãn tính chất này được gọi là *nhóm giải được*. *Như vậy: nhóm Galois của một đa thức là giải được khi nghiệm đa thức đó biểu diễn được bằng căn thức.*

### 7. Nhóm các hoán vị

Tập các hoán vị của $n$ số tự nhiên đầu tiên tạo thành một nhóm với luật hợp thành. Kí hiệu nhóm này là $S_n$. $S_n$ đôi khi còn được gọi là *nhóm đối xứng*. Số các phần tử của $S_n$ là $n!$.

Xét một phần tử bất kì $f$ của nhóm này. Theo định nghĩa, $f$ là một song ánh từ tập $\{1, 2, \ldots, n\}$ vào chính nó. Ta xét tập tất cả các ánh xạ là lũy thừa của $f$, đó là: $1, f, f^2, \ldots$, ở đây, ánh xạ đồng nhất $1$ được xem là $f^0$. Chẳng hạn với $n = 4$, nếu có $f(1) = 3, f(3) = 4, f(4) = 1, f(2) = 2$ thì viết $(1\ 3\ 4)(2)$.

**Bài tập 7.1.** *Dãy các số $k, f(k), f^2(k), \ldots$ là tuần hoàn, trong đó $k$ là một số tự nhiên mà $1 \le k \le n$.*

Như vậy tập $n$ số tự nhiên đầu tiên được chia thành các tập rời nhau có dạng như tập hợp trên, các tập hợp này được gọi là các *quỹ đạo* của ánh xạ $f$. Mặt khác, việc chia tập $n$ số tự nhiên đầu tiên thành các tập con có thứ tự sẽ xác định một song ánh duy nhất từ tập $n$ số tự nhiên vào chính nó, nghĩa là một phần tử của $S_n$.

**Ví dụ 3.**
- *Giả thiết $n = 3$. Khi đó ta có các ánh xạ chẳng hạn: $(123), (132), (12)(3), (1)(23)$, v.v…*
- *Chú ý rằng hai ánh xạ $(123)$ và $(231)$ bằng nhau, chúng đều có $f(1) = 2, f(2) = 3, f(3) = 1$.*
- *Thông thường các tập hợp chỉ có $1$ phần tử sẽ bị bỏ qua: thay vì $(12)(3)$ ta chỉ viết $(12)$. Tuy nhiên ánh xạ đơn vị được kí hiệu là $(1)$.*

Các hoán vị mà chỉ đổi chỗ đúng $2$ số cho nhau được gọi là các *chuyển vị*: $(12), (23), (13), \ldots$ Các hoán vị mà quỹ đạo của nó chỉ có một tập có hơn $1$ phần tử ví dụ $(123), (132), (1234)$ được gọi là các hoán vị vòng quanh hoặc các *xích*. Trong nhóm $S_n$, xích $f = (i_1, i_2, \ldots, i_k)$ thỏa mãn $f^k = (1)$ (ánh xạ đơn vị). Số $k$ được gọi là *cấp* của xích. Ta nói hai hoán vị $f$ và $g$ là *liên hợp* nếu tồn tại một hoán vị $h$ sao cho $f = hgh^{-1}$.

Hai hoán vị là *liên hợp* khi và chỉ khi chúng có cùng số phần tử trong các tập quỹ đạo của nó.

**Bài tập 7.2.** *Hai hoán vị $(134)(25)$ và $(324)(15)$ là liên hợp trong nhóm $S_5$.*

Một cách trực quan ta thấy rằng một phép hoán vị có thể nhận được bằng cách chuyển vị liên tiếp theo một nguyên tắc nào đó các số cạnh nhau. Người đọc cũng có thể tự đưa ra một thuật toán để xây dựng việc phân tích này. Về nguyên tắc, có thể có nhiều cách phân tích như vậy, chẳng hạn $(13) = (12)(23)(12) = (23)(12)(23)$. Tuy nhiên số các chuyển vị cần dùng luôn là một số chẵn hoặc một số lẻ và ta sẽ gọi hoán vị đó tương ứng là *chẵn* hoặc *lẻ*.

Tập hợp tất cả các hoán vị chẵn trong $S_n$ lập thành một nhóm con trong $S_n$, kí hiệu là $A_n$. Nhóm con này là chuẩn tắc với nhóm thương là nhóm xiclic cấp $2$. Thật vậy, đồng cấu từ $S_n$ vào nhóm xiclic $\mathbb{Z}_2$ được xác định như sau: $\varphi(f) = 0$ nếu $f$ là hoán vị chẵn và $\varphi(f) = 1$ nếu $f$ là hoán vị lẻ.

**Định lí 4.** *Nhóm $S_5$ không giải được.*

Thực ra, $S_5$ chứa một nhóm con chuẩn tắc duy nhất là $A_5$ và $A_5$ thì không chứa một nhóm con chuẩn tắc nào trong nó. Việc chứng minh điều này không khó, chỉ sử dụng những tính chất đã nêu ở trên của các hoán vị, xin dành cho bạn đọc tự tìm hiểu.

### 8. Phương trình $x^5 - 4x + 2 = 0$ không giải được bằng căn thức

Trong mục này ta sẽ chứng minh rằng phương trình $x^5 - 4x + 2 = 0$ không giải được bằng căn thức bằng cách chỉ ra nhóm Galois của mở rộng phân rã của đa thức $x^5 - 4x + 2$ trên trường $T$ chứa các căn bậc $5$ của $1$ là nhóm $S_5$. Hay nói cách khác, tất cả các hoán vị của các nghiệm của $S_5$ đều tương ứng với một tự đồng cấu của trường phân rã $K$ của đa thức $x^5 - 4x + 2$. Gọi $G$ là nhóm Galois của mở rộng $K \supset T$.

Bằng khảo sát hàm số ta thấy rằng đa thức $x^5 - 4x + 2$ là bất khả quy, có $3$ nghiệm thực và $2$ nghiệm phức. Như vậy, theo bài tập 2.1, với hai nghiệm bất kì của đa thức này, luôn tồn tại một ánh xạ từ $G$ biến nghiệm này thành nghiệm kia. Ta nói nhóm $G$ tác động *bắc cầu* lên tập nghiệm.

Mặt khác, hai nghiệm phức của đa thức $x^5 - 4x + 2 = 0$ liên hợp với nhau. Từ đó, ánh xạ liên hợp phức khi hạn chế lên $K$ xác định một phép chuyển vị hai nghiệm phức với nhau (giữ nguyên các nghiệm thực kia).

Ta sẽ chứng minh rằng trong nhóm $S_5$, một nhóm con tác động bắc cầu lên tập $\{1, 2, 3, 4, 5\}$ và chứa một chuyển vị sẽ bằng cả nhóm $S_5$. Vì mọi hoán vị là tích của các chuyển vị nên thực ra ta chỉ cần chứng minh nhóm con này chứa tất cả các chuyển vị.

Ta chia tập hợp $\{1, 2, 3, 4, 5\}$ thành các tập con như sau. Ta nói $i$ và $j$ tương đương nhau nếu $(i, j)$ nằm trong $G$. Dễ thấy nếu $i$ tương đương $j$ và $j$ tương đương $k$ thì $i$ và $k$ tương đương. Thật vậy, ta có $(i, j)(j, k)(i, j) = (i, k)$. Từ đó $\{1, 2, 3, 4, 5\}$ được phân hoạch thành các tập tương đương.

**Bài tập 8.1.** *Chứng minh rằng nếu $i$ và $j$ tương đương và $f$ là một phần tử của $G$ thì $f(i)$ và $f(j)$ là tương đương.*

Như vậy, các phần tử của $G$ biến một lớp tương đương này vào một lớp tương đương khác. Ta kết luận rằng số phần tử của các lớp tương đương bằng nhau. Vì $5$ là số nguyên tố nên chỉ có thể có hai khả năng, hoặc là có $5$ lớp tương đương hoặc là chỉ có $1$ lớp tương đương. Trường hợp đầu mâu thuẫn với giả thiết $G$ tác động bắc cầu lên $\{1, 2, 3, 4, 5\}$ (và chứa một chuyển vị). Từ đó suy ra chỉ có $1$ lớp tương đương. Nghĩa là $G$ chứa tất cả các chuyển vị, từ đó $G = S_5$.

Theo trên nhóm $S_5$ không giải được do đó phương trình $x^5 - 4x + 2 = 0$ không giải được.

Để hiểu sâu thêm về vấn đề này các bạn có thể tham khảo các tài liệu sau:

1. S. Lang, *Đại số*.
2. B.L. Van der Waerden, *Algebra*.
3. E. Artin, *Galois Theory*.
