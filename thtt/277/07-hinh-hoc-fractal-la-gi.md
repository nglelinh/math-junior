---
layout: thtt_article
title: "Hình học Fractal là gì?"
slug: "07-hinh-hoc-fractal-la-gi"
section: "Giới thiệu về toán học cao cấp"
author: "Hoàng Chúng (Tp Hồ Chí Minh)"
issue: 277
month: "07"
year: 2000
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/277/07-hinh-hoc-fractal-la-gi/
---

Hình học Ơclit (Euclid) được giới thiệu ở trường trung học với việc khảo sát các hình đa giác, hình tròn, hình đa diện, hình cầu, hình nón, v.v... Hơn hai nghìn năm qua, hình học Euclid đã có tác dụng to lớn đối với nền văn minh nhân loại, từ chỗ đo đạc ruộng đất đến vẽ đồ án xây dựng nhà cửa, chế tạo vật dụng và máy móc, từ chỗ mô tả quỹ đạo của các hành tinh trong hệ Mặt Trời đến mô tả cấu trúc của nguyên tử. Tuy nhiên, qua hình học Euclid ta nhìn mọi vật dưới dạng "đều đặn", "trơn tru". Với những hình dạng trong hình học Euclid, ta không thể hình dung và mô tả được nhiều vật thể rất quen thuộc chung quanh ta như quả núi, bờ biển, đám mây, nhiều bộ phận trong cơ thể người (phổi, mạch máu, ...) v.v... là những vật thể cực kì *không đều đặn, rất gồ ghề*. Một ví dụ đơn giản: bờ biển đảo Phú Quốc dài bao nhiêu? Ta không thể có được câu trả lời, nếu dùng cách đo hình học quen thuộc, dù thước đo có nhỏ mấy đi nữa, ta cũng đã bỏ qua những lồi lõm giữa hai đầu của thước đo ấy, nhất là chỗ bờ đá nhấp nhô; và với thước đo càng nhỏ, ta có kết quả càng lớn.

Hình học *Phractơn (Fractal)* ra đời đã góp phần giải quyết bất lực nói trên của hình học Euclid. Trước hết, ta tìm hiểu về Fractal qua vài ví dụ:

## Đường cong von Koch

Lấy một đoạn thẳng $AB$ bất kì ($K_0$, hình 1); chia $AB$ ra ba phần bằng nhau ($AC = CD = DB$), dựng tam giác đều $CED$ trên đoạn thẳng ở giữa, rồi xóa cạnh $CD$ đi, ta được hình $K_1$. Quy tắc biến đổi từ hình ban đầu $K_0$ thành hình $K_1$ gọi là *quy tắc sinh*. Áp dụng quy tắc sinh này về cùng một phía theo chiều từ $A$ đến $B$ với bốn đoạn thẳng của $K_1$ ta được $K_2$, với 16 đoạn thẳng của $K_2$ ta được $K_3$,... Áp dụng quy tắc sinh vô hạn lần, ta được đường cong *von Koch* $K$ mà $K_n$ là một hình ảnh gần đúng. Đường cong này mang tên nhà toán học Thụy Điển Vôn Côc (1870 – 1924).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/fractal-hinh-1-koch.svg' | relative_url }}" alt="Hình 1: Đường cong von Koch K0 đến Kn">
  <figcaption>Hình 1: Đường cong von Koch</figcaption>
</figure>

Nếu lấy hình ban đầu là một tam giác đều và áp dụng quy tắc sinh trên đây đối với mỗi cạnh của tam giác, thì ta được một hình gọi là *bông tuyết von Koch* (hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/fractal-hinh-2-snowflake.svg' | relative_url }}" alt="Hình 2: Bông tuyết von Koch">
  <figcaption>Hình 2: Bông tuyết von Koch</figcaption>
</figure>

## Thảm Sierpinski

Hình đầu tiên là một tam giác đều $S_0$ (hình 3). Quy tắc sinh: chia $S_0$ ra bốn hình tam giác đều bằng nhau, rồi xóa đi tam giác đều ở giữa, ta được $S_1$. Áp dụng quy tắc sinh đối với ba tam giác đều của $S_1$ ta được $S_2$, đối với 9 tam giác đều của $S_2$ ta được $S_3$, v.v... Áp dụng quy tắc này vô hạn lần, ta được *thảm Sierpinski* (tên nhà toán học Ba Lan Xiepinxki 1882–1969).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/fractal-hinh-3-sierpinski.svg' | relative_url }}" alt="Hình 3: Thảm Sierpinski S0 đến S4">
  <figcaption>Hình 3: Thảm Sierpinski</figcaption>
</figure>

Đường cong *von Koch* và thảm *Sierpinski* có tính *đồng dạng nội tại* hay *tự đồng dạng*, theo nghĩa là một bộ phận của nó đồng dạng với chính nó. Trên hình 1, $K_1$ gồm 4 phần, mỗi phần đồng dạng với $K_0$ theo tỉ số đồng dạng $1/3$; $K_2$ gồm 4 phần, mỗi phần đồng dạng với $K_1$ theo tỉ số $1/3$; v.v... Áp dụng quy tắc sinh vô hạn lần, ta được đường cong $K$ gồm 4 phần, mỗi phần đồng dạng với $K$ theo tỉ số $1/3$. Tương tự, trên hình 3, $S_n$ gồm 3 phần, mỗi phần đồng dạng với $S_{n-1}$ theo tỉ số đồng dạng $1/2$ và áp dụng quy tắc sinh vô hạn lần ta được thảm Sierpinski $S$ gồm 3 phần, mỗi phần đồng dạng với $S$ theo tỉ số đồng dạng $1/2$.

## Những hình tự đồng dạng thuộc một lớp các Fractal

Với Fractal, có thể mở rộng khái niệm về *thứ nguyên (số chiều)*, để mô tả những đối tượng không đều đặn, gồ ghề.

Trong hình học Euclid, ta nói đường thẳng có thứ nguyên 1 (số chiều là 1), theo nghĩa mỗi điểm trên đường thẳng được xác định bởi 1 số (tọa độ của điểm ấy); mặt phẳng có thứ nguyên 2 (số chiều là 2), vì mỗi điểm trong mặt phẳng được xác định bởi cặp số $(x, y)$; chúng ta đang sống trong không gian 3 chiều (thứ nguyên là 3) vì bộ ba số $(x, y, z)$ đủ để xác định một điểm trong không gian.

Thứ nguyên của một đối tượng hình học có thể định nghĩa một cách khác.

Xét các hình quen thuộc: đoạn thẳng, hình vuông, hình lập phương. Có thể chia mỗi hình này ra $N$ phần, mỗi phần đồng dạng với hình ban đầu theo tỉ số $1/k$; với đoạn thẳng thì $N = k$, với hình vuông thì $N = k^2$, với hình lập phương thì $N = k^3$. Hình 4 minh họa điều này với $k = 3$. Ta nói đoạn thẳng có thứ nguyên 1, tương ứng với số mũ $d = 1$ trong công thức $N = k^d$; hình vuông có thứ nguyên 2, tương ứng với $d = 2$ và hình lập phương có thứ nguyên 3, tương ứng với $d = 3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/fractal-hinh-4-dimension.svg' | relative_url }}" alt="Hình 4: Minh họa thứ nguyên với k = 3">
  <figcaption>Hình 4</figcaption>
</figure>

Một cách tổng quát, nếu có thể chia một hình $H$ cho trước ra $N$ phần, mỗi phần đồng dạng với $H$ theo tỉ số $\dfrac{1}{k}$ mà $N = k^d$ thì ta nói $H$ có *thứ nguyên* $d$. Lấy lôgarit hai vế của đẳng thức trên (theo cùng một cơ số), ta có:

$$\log N = d \log k \quad \text{hay} \quad d = \frac{\log N}{\log k}.$$

Đường cong *von Koch* $K$ có thể chia ra $N = 4$ phần, mỗi phần đồng dạng với $K$ theo tỉ số $\dfrac{1}{k} = \dfrac{1}{3}$, do đó đường cong *von Koch* có thứ nguyên là $d = \dfrac{\log 4}{\log 3} \approx 1{,}2619$.

Thảm Sierpinski $S$ có thứ nguyên $d = \dfrac{\log 3}{\log 2} \approx 1{,}585$, vì $S$ có thể chia ra $N = 3$ phần, mỗi phần đồng dạng với $S$ theo tỉ số $\dfrac{1}{2}$.

Bạn đọc dễ dàng tính được thứ nguyên của các fractal trong *bụi (bụi bặm) Cantor* (hình 5) và hình 6.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/fractal-hinh-5-cantor.svg' | relative_url }}" alt="Hình 5: Bụi Cantor C0, C1, C2">
  <figcaption>Hình 5</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/fractal-hinh-6-vicsek.svg' | relative_url }}" alt="Hình 6: Fractal tự đồng dạng từ hình vuông">
  <figcaption>Hình 6</figcaption>
</figure>

Các fractal tự đồng dạng là một lớp con của các *fractal tự-aphin* (hình được thu nhỏ theo những phương khác nhau với những tỉ lệ khác nhau). Đó là các *fractal tất định* (được xây dựng bằng cách áp dụng *một quy tắc sinh* một cách xác định vô hạn lần), khác với *fractal ngẫu nhiên*.

Các fractal giúp mô tả rất nhiều sự vật và hiện tượng xung quanh ta. Đường cong *von Koch* là hình ảnh của nhiều bờ biển gồ ghề; *bụi Cantor* mô tả sự phân bố theo thời gian của các lỗi trong các đường dây truyền tin; mép mảnh vỡ của cái đĩa có hình dạng fractal, v.v... Chú ý rằng bông tuyết *von Koch* có chu vi dài vô hạn (bạn đọc có thể chứng minh dễ dàng), nhưng bao một diện tích hữu hạn (không vượt quá diện tích hình tròn ngoại tiếp tam giác ban đầu); tương tự như vậy, có những fractal trong không gian có diện tích bề mặt là vô hạn nhưng bao một thể tích hữu hạn. Những fractal đó giúp mô tả nhiều sự vật trong thiên nhiên, như hệ thống mạch máu, các phế nang trong cơ thể người (có cấu trúc fractal để chiếm diện tích tối đa trong một thể tích nhất định).

Hình học fractal mới ra đời cách đây chưa đầy 30 năm. Tuy rằng đường cong *von Koch*, thảm *Sierpinski*, bụi *Cantor* cũng như ý tưởng quan trọng về *thứ nguyên phân số* (Hausdorff, Besicovitch, ...) đã có từ cuối thế kỉ 19, đầu thế kỉ 20 (chú ý rằng đường cong *von Koch* là một đường cong liên tục không có tiếp tuyến tại bất cứ điểm nào), nhưng có thể coi nhà toán học Ba Lan Bơnoa Manđenbrôt (Benoit Mandelbrot) là người khai sinh ra hình học fractal. Thuật ngữ *fractal* do B. Mandelbrot đưa ra (dựa vào từ latin "fractus", có nghĩa là "phân đoạn", và cũng có nghĩa là "không đều", "gồ ghề") và sớm được giới khoa học thừa nhận. Hình học fractal đã phát triển rất nhanh chóng, gắn liền với *đồ họa vi tính*, có thể nói rằng nếu không có đồ họa vi tính thì hình học fractal không thể có diện mạo như hiện nay.

*Benoit Mandelbrot* là một nhà khoa học rất độc đáo. Năm 20 tuổi, thi đỗ vào École Normale Supérieure (trường Đại học Sư phạm), trường đại học danh tiếng bậc nhất của Pháp, ông chỉ học ở đó có một ngày, vì thấy xu hướng nghiên cứu của các nhà toán học ở đây quá thiên về lí thuyết trừu tượng không phù hợp với mình. Ông lại thi đỗ vào trường đại học nổi tiếng khác là École Polytechnique (Trường Đại học Bách Khoa), sau đó học tiếp một trường đại học Công nghệ ở Mỹ. Với thiên tài về tư duy hình ảnh và trực giác hình học, được sự trợ giúp của máy tính, ông đã đi vào rất nhiều lĩnh vực khoa học khác nhau (toán học, kinh tế học, kĩ thuật, sinh lí học...) và phát hiện nhiều ứng dụng lí thú của hình học fractal.

Chú ý rằng trong tháng 10-1999, ở Hà Nội có một triển lãm mang tên *"Trong thế giới các fractal"*, giới thiệu nhiều fractal rất đẹp và vai trò của hình học fractal. Sách giáo khoa toán học phổ thông gần đây ở nhiều nước cũng đã giới thiệu một vài fractal.

Bạn đọc quan tâm đến những ứng dụng rất phong phú của hình học fractal có thể tìm đọc cuốn sách *"Những điều kì thú về các hình thái hỗn loạn CHAOS"* của Nguyễn Ngọc Giao (NXB Giáo dục, 1998). Muốn hiểu thêm về Benoit Mandelbrot, có thể tìm trên Internet theo địa chỉ: `http://www-history.mcs.st-and.ac.uk/history/mat.../mandelbrot.html`
